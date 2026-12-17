# gui.Scaleform.framework.entities.BaseDAAPIComponent runtime API

- Module: gui.Scaleform.framework.entities.BaseDAAPIComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:18Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.entities.BaseDAAPIComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "BaseDAAPIComponentMeta", 
    "BaseDAAPIModule", 
    "EVENT_BUS_SCOPE", 
    "IGuiLoader", 
    "_logger", 
    "_registerReloadedComponent", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent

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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_disposeS", 
    "as_populateS", 
    "getAlias", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.as_disposeS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/BaseDAAPIComponentMeta.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.as_populateS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/BaseDAAPIComponentMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/BaseDAAPIComponentMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/BaseDAAPIComponentMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.registerFlashComponent

- Kind: method
- Signature: (self, component, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "alias"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/BaseDAAPIComponentMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/BaseDAAPIComponentMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_destroy", 
    "_getPyReloading", 
    "_populate", 
    "_printOverrideError", 
    "app", 
    "setEnvironment", 
    "setFlashObject", 
    "setPyReloading"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIModule.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._getPyReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIModule.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIModule.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._printOverrideError

- Kind: method
- Signature: (self, methodName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "methodName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIModule.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIModule.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setFlashObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "movieClip", 
      "autoPopulate", 
      "setScript"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIModule.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setPyReloading

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIModule.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent._registerReloadedComponent

- Kind: function
- Signature: (viewPy, componentsSnapshot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewPy", 
      "componentsSnapshot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.as_disposeS (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.as_populateS (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._dispose (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getActive (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.setActive (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.components (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._destroy (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._getPyReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._populate (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._printOverrideError (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setEnvironment (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setFlashObject (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setPyReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.app (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.entities.BaseDAAPIComponent — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.framework.entities.BaseDAAPIComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.framework.entities.BaseDAAPIComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:18Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 53 relationships.
