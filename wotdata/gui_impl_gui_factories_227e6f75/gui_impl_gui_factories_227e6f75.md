# gui.impl.gui_factories runtime API

- Module: gui.impl.gui_factories
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:03Z
- Symbols: 138
- Resources: 0

## Runtime symbols

### gui.impl.gui_factories

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "BaseDAAPIModule", 
    "BaseGuiEntityFactory", 
    "DAAPIModuleFactory", 
    "GuiEntitiesFactories", 
    "IS_DEVELOPMENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LoadViewEvent", 
    "SoftException", 
    "View", 
    "ViewComponent", 
    "ViewFactory", 
    "WindowLayer", 
    "WulfPackageLayoutAdapter", 
    "_getDefaultFactories", 
    "absolute_import", 
    "getargspec", 
    "typing"
  ]
}

### gui.impl.gui_factories.BaseDAAPIComponent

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

### gui.impl.gui_factories.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

### gui.impl.gui_factories.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

### gui.impl.gui_factories.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent", 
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

### gui.impl.gui_factories.BaseDAAPIModule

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

### gui.impl.gui_factories.BaseDAAPIModule._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIModule", 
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

### gui.impl.gui_factories.BaseDAAPIModule._getPyReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIModule", 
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

### gui.impl.gui_factories.BaseDAAPIModule._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIModule", 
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

### gui.impl.gui_factories.BaseDAAPIModule._printOverrideError

- Kind: method
- Signature: (self, methodName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIModule", 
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

### gui.impl.gui_factories.BaseDAAPIModule.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.BaseDAAPIModule"
}

### gui.impl.gui_factories.BaseDAAPIModule.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIModule", 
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

### gui.impl.gui_factories.BaseDAAPIModule.setFlashObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIModule", 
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

### gui.impl.gui_factories.BaseDAAPIModule.setPyReloading

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIModule", 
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

### gui.impl.gui_factories.BaseGuiEntityFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "create", 
    "getManagedLayers", 
    "initialize", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gui_factories.BaseGuiEntityFactory.create

- Kind: method
- Signature: (self, settings, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseGuiEntityFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.gui_factories.BaseGuiEntityFactory.getManagedLayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseGuiEntityFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.BaseGuiEntityFactory.initialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseGuiEntityFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pyEntity", 
      "gfxEntity", 
      "extra"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.BaseGuiEntityFactory.validate

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.BaseGuiEntityFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.DAAPIModuleFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "create", 
    "initialize", 
    "validate"
  ], 
  "bases": [
    "gui.impl.gui_factories.BaseGuiEntityFactory"
  ]
}

### gui.impl.gui_factories.DAAPIModuleFactory.create

- Kind: method
- Signature: (self, settings, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.DAAPIModuleFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.gui_factories.DAAPIModuleFactory.initialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.DAAPIModuleFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pyEntity", 
      "gfxEntity", 
      "extra"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.DAAPIModuleFactory.validate

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.DAAPIModuleFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.GuiEntitiesFactories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addSettings", 
    "clearSettings", 
    "factory", 
    "getAliasByEvent", 
    "getSettings", 
    "initSettings", 
    "initialize", 
    "makeShowPopoverEvent", 
    "removeSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gui_factories.GuiEntitiesFactories.addSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.GuiEntitiesFactories.clearSettings

- Kind: method
- Signature: (self, aliases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aliases"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.GuiEntitiesFactories.factory

- Kind: method
- Signature: (self, alias, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.gui_factories.GuiEntitiesFactories.getAliasByEvent

- Kind: method
- Signature: (self, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.GuiEntitiesFactories.getSettings

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.GuiEntitiesFactories.initSettings

- Kind: method
- Signature: (self, settingsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.GuiEntitiesFactories.initialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "pyEntity", 
      "gfxEntity", 
      "factoryIdx", 
      "extra"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.GuiEntitiesFactories.makeShowPopoverEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "loadParams", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.GuiEntitiesFactories.removeSettings

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.gui_factories.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.gui_factories.LoadViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.impl.gui_factories.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.impl.gui_factories.View

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__tutorialLoader", 
    "_destroy", 
    "_populate", 
    "alias", 
    "canBeClosed", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "initSoundManager", 
    "isViewModal", 
    "isVisible", 
    "key", 
    "layer", 
    "onFocusIn", 
    "setCurrentScope", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "setupContextHints", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "viewScope"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta", 
    "gui.Scaleform.framework.entities.view_interface.ViewInterface"
  ]
}

### gui.impl.gui_factories.View._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.View._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.View.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.View"
}

### gui.impl.gui_factories.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.View.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.View.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.View.getUniqueName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.View.initSoundManager

- Kind: method
- Signature: (self, soundSpace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundSpace"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.View.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.View.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.View.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.View"
}

### gui.impl.gui_factories.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.View"
}

### gui.impl.gui_factories.View.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.View.setCurrentScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.View.setParentWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.View.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.View.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.View.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.View"
}

### gui.impl.gui_factories.View.setupContextHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hintID", 
      "hintsArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.View"
}

### gui.impl.gui_factories.View.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.View"
}

### gui.impl.gui_factories.View.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.View"
}

### gui.impl.gui_factories.View.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.View"
}

### gui.impl.gui_factories.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.gui_factories.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.gui_factories.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.gui_factories.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "create", 
    "initialize", 
    "validate"
  ], 
  "bases": [
    "gui.impl.gui_factories.DAAPIModuleFactory"
  ]
}

### gui.impl.gui_factories.ViewFactory.create

- Kind: method
- Signature: (self, settings, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.gui_factories.ViewFactory.initialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pyEntity", 
      "gfxEntity", 
      "extra"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.ViewFactory.validate

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.ViewFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_WulfPackageLayoutAdapter__app", 
    "_WulfPackageLayoutAdapter__eManager", 
    "_WulfPackageLayoutAdapter__isDestroyed", 
    "_WulfPackageLayoutAdapter__key", 
    "_WulfPackageLayoutAdapter__loadID", 
    "_WulfPackageLayoutAdapter__onShowingStatusChanged", 
    "_WulfPackageLayoutAdapter__onStatusChanged", 
    "_WulfPackageLayoutAdapter__onViewLoaded", 
    "_WulfPackageLayoutAdapter__scope", 
    "_WulfPackageLayoutAdapter__settings", 
    "_WulfPackageLayoutAdapter__sfWindow", 
    "_WulfPackageLayoutAdapter__window", 
    "_WulfPackageLayoutAdapter__windowLoad", 
    "alias", 
    "content", 
    "create", 
    "destroy", 
    "getAlias", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "initWindow", 
    "isCreated", 
    "isDisposed", 
    "isViewModal", 
    "key", 
    "layer", 
    "load", 
    "onCreated", 
    "onDispose", 
    "onDisposed", 
    "onWulfViewLoadError", 
    "onWulfViewLoaded", 
    "setEnvironment", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "shoudBeWrapped", 
    "uiImpl", 
    "uniqueName", 
    "validate", 
    "viewScope"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.initWindow

- Kind: method
- Signature: (self, windowClass, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "windowClass"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.isCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.isDisposed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.setParentWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.shoudBeWrapped

- Kind: method
- Signature: (cls, windowClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "windowClass"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.validate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.gui_factories.WulfPackageLayoutAdapter.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

### gui.impl.gui_factories._getDefaultFactories

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_factories.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_factories.getargspec

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/backport/inspect.py", 
    "first_line": 23, 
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

- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent._dispose (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent.getActive (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent.setActive (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_PROPERTY → gui.impl.gui_factories.BaseDAAPIComponent.components (Runtime property descriptor)
- gui.impl.gui_factories.BaseDAAPIComponent — DECLARES_PROPERTY → gui.impl.gui_factories.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- gui.impl.gui_factories.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- gui.impl.gui_factories.BaseDAAPIModule — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIModule._destroy (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIModule — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIModule._getPyReloading (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIModule — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIModule._populate (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIModule — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIModule._printOverrideError (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIModule — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIModule.setEnvironment (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIModule — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIModule.setFlashObject (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIModule — DECLARES_METHOD → gui.impl.gui_factories.BaseDAAPIModule.setPyReloading (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIModule — DECLARES_PROPERTY → gui.impl.gui_factories.BaseDAAPIModule.app (Runtime property descriptor)
- gui.impl.gui_factories.BaseDAAPIModule — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta (Runtime class __bases__)
- gui.impl.gui_factories.BaseGuiEntityFactory — DECLARES_METHOD → gui.impl.gui_factories.BaseGuiEntityFactory.create (Runtime class dictionary)
- gui.impl.gui_factories.BaseGuiEntityFactory — DECLARES_METHOD → gui.impl.gui_factories.BaseGuiEntityFactory.getManagedLayers (Runtime class dictionary)
- gui.impl.gui_factories.BaseGuiEntityFactory — DECLARES_METHOD → gui.impl.gui_factories.BaseGuiEntityFactory.initialize (Runtime class dictionary)
- gui.impl.gui_factories.BaseGuiEntityFactory — DECLARES_METHOD → gui.impl.gui_factories.BaseGuiEntityFactory.validate (Runtime class dictionary)
- gui.impl.gui_factories.BaseGuiEntityFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gui_factories.DAAPIModuleFactory — DECLARES_METHOD → gui.impl.gui_factories.DAAPIModuleFactory.create (Runtime class dictionary)
- gui.impl.gui_factories.DAAPIModuleFactory — DECLARES_METHOD → gui.impl.gui_factories.DAAPIModuleFactory.initialize (Runtime class dictionary)
- gui.impl.gui_factories.DAAPIModuleFactory — DECLARES_METHOD → gui.impl.gui_factories.DAAPIModuleFactory.validate (Runtime class dictionary)
- gui.impl.gui_factories.DAAPIModuleFactory — INHERITS → gui.impl.gui_factories.BaseGuiEntityFactory (Runtime class __bases__)
- gui.impl.gui_factories.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_factories.GuiEntitiesFactories.addSettings (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_factories.GuiEntitiesFactories.clearSettings (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_factories.GuiEntitiesFactories.factory (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_factories.GuiEntitiesFactories.getAliasByEvent (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_factories.GuiEntitiesFactories.getSettings (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_factories.GuiEntitiesFactories.initSettings (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_factories.GuiEntitiesFactories.initialize (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_factories.GuiEntitiesFactories.makeShowPopoverEvent (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_factories.GuiEntitiesFactories.removeSettings (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gui_factories.LoadViewEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.impl.gui_factories.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_METHOD → gui.impl.gui_factories.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent — DECLARES_PROPERTY → gui.impl.gui_factories.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.gui_factories.ViewComponent — DECLARES_PROPERTY → gui.impl.gui_factories.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.gui_factories.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.gui_factories.ViewFactory — DECLARES_METHOD → gui.impl.gui_factories.ViewFactory.create (Runtime class dictionary)
- gui.impl.gui_factories.ViewFactory — DECLARES_METHOD → gui.impl.gui_factories.ViewFactory.initialize (Runtime class dictionary)
- gui.impl.gui_factories.ViewFactory — DECLARES_METHOD → gui.impl.gui_factories.ViewFactory.validate (Runtime class dictionary)
- gui.impl.gui_factories.ViewFactory — INHERITS → gui.impl.gui_factories.DAAPIModuleFactory (Runtime class __bases__)
- gui.impl.gui_factories.View — DECLARES_METHOD → gui.impl.gui_factories.View._destroy (Runtime class dictionary)
- gui.impl.gui_factories.View — DECLARES_METHOD → gui.impl.gui_factories.View._populate (Runtime class dictionary)
- gui.impl.gui_factories.View — DECLARES_METHOD → gui.impl.gui_factories.View.canBeClosed (Runtime class dictionary)
- gui.impl.gui_factories.View — DECLARES_METHOD → gui.impl.gui_factories.View.getCurrentScope (Runtime class dictionary)
- gui.impl.gui_factories.View — DECLARES_METHOD → gui.impl.gui_factories.View.getParentWindow (Runtime class dictionary)
- gui.impl.gui_factories.View — DECLARES_METHOD → gui.impl.gui_factories.View.getSubContainersSettings (Runtime class dictionary)
- gui.impl.gui_factories.View — DECLARES_METHOD → gui.impl.gui_factories.View.getUniqueName (Runtime class dictionary)
- gui.impl.gui_factories.View — DECLARES_METHOD → gui.impl.gui_factories.View.initSoundManager (Runtime class dictionary)
- gui.impl.gui_factories.View — DECLARES_METHOD → gui.impl.gui_factories.View.isViewModal (Runtime class dictionary)
- gui.impl.gui_factories.View — DECLARES_METHOD → gui.impl.gui_factories.View.isVisible (Runtime class dictionary)
- gui.impl.gui_factories.View — DECLARES_METHOD → gui.impl.gui_factories.View.onFocusIn (Runtime class dictionary)
- gui.impl.gui_factories.View — DECLARES_METHOD → gui.impl.gui_factories.View.setCurrentScope (Runtime class dictionary)
- gui.impl.gui_factories.View — DECLARES_METHOD → gui.impl.gui_factories.View.setParentWindow (Runtime class dictionary)
- gui.impl.gui_factories.View — DECLARES_METHOD → gui.impl.gui_factories.View.setSettings (Runtime class dictionary)
- gui.impl.gui_factories.View — DECLARES_METHOD → gui.impl.gui_factories.View.setUniqueName (Runtime class dictionary)
- gui.impl.gui_factories.View — DECLARES_METHOD → gui.impl.gui_factories.View.setupContextHints (Runtime class dictionary)
- gui.impl.gui_factories.View — DECLARES_PROPERTY → gui.impl.gui_factories.View.alias (Runtime property descriptor)
- gui.impl.gui_factories.View — DECLARES_PROPERTY → gui.impl.gui_factories.View.key (Runtime property descriptor)
- gui.impl.gui_factories.View — DECLARES_PROPERTY → gui.impl.gui_factories.View.layer (Runtime property descriptor)
- gui.impl.gui_factories.View — DECLARES_PROPERTY → gui.impl.gui_factories.View.settings (Runtime property descriptor)
- gui.impl.gui_factories.View — DECLARES_PROPERTY → gui.impl.gui_factories.View.soundManager (Runtime property descriptor)
- gui.impl.gui_factories.View — DECLARES_PROPERTY → gui.impl.gui_factories.View.uiImpl (Runtime property descriptor)
- gui.impl.gui_factories.View — DECLARES_PROPERTY → gui.impl.gui_factories.View.uniqueName (Runtime property descriptor)
- gui.impl.gui_factories.View — DECLARES_PROPERTY → gui.impl.gui_factories.View.viewScope (Runtime property descriptor)
- gui.impl.gui_factories.View — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta (Runtime class __bases__)
- gui.impl.gui_factories.View — INHERITS → gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)
- gui.impl.gui_factories.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.create (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.destroy (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.getAlias (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.getCurrentScope (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.getParentWindow (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.getSubContainersSettings (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.initWindow (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.isCreated (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.isDisposed (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.isViewModal (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.load (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.setEnvironment (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.setParentWindow (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.setSettings (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.setUniqueName (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.shoudBeWrapped (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.impl.gui_factories.WulfPackageLayoutAdapter.validate (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.impl.gui_factories.WulfPackageLayoutAdapter.alias (Runtime property descriptor)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.impl.gui_factories.WulfPackageLayoutAdapter.content (Runtime property descriptor)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.impl.gui_factories.WulfPackageLayoutAdapter.key (Runtime property descriptor)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.impl.gui_factories.WulfPackageLayoutAdapter.layer (Runtime property descriptor)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.impl.gui_factories.WulfPackageLayoutAdapter.settings (Runtime property descriptor)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.impl.gui_factories.WulfPackageLayoutAdapter.uiImpl (Runtime property descriptor)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.impl.gui_factories.WulfPackageLayoutAdapter.uniqueName (Runtime property descriptor)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.impl.gui_factories.WulfPackageLayoutAdapter.viewScope (Runtime property descriptor)
- gui.impl.gui_factories.WulfPackageLayoutAdapter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gui_factories — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:03Z | runtime_introspection | Read-only REPL inventory: 138 symbols and 134 relationships.
