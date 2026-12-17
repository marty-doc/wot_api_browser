# gui.impl.gui_loader runtime API

- Module: gui.impl.gui_loader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:04Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### gui.impl.gui_loader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "GraphicsOptimizationManager", 
    "GuiApplication", 
    "GuiEntitiesFactories", 
    "GuiLoader", 
    "IGuiLoader", 
    "absolute_import", 
    "typing"
  ]
}

### gui.impl.gui_loader.GraphicsOptimizationManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_GraphicsOptimizationManager__addWindowListeners", 
    "_GraphicsOptimizationManager__handleGuiVisibility", 
    "_GraphicsOptimizationManager__invalidateRectangles", 
    "_GraphicsOptimizationManager__isOptimizationAvailable", 
    "_GraphicsOptimizationManager__isOptimizationEnabled", 
    "_GraphicsOptimizationManager__onAppResolutionChanged", 
    "_GraphicsOptimizationManager__onSettingsChanged", 
    "_GraphicsOptimizationManager__onWindowPositionChanged", 
    "_GraphicsOptimizationManager__onWindowShowingStatusChanged", 
    "_GraphicsOptimizationManager__onWindowSizeChanged", 
    "_GraphicsOptimizationManager__optimizationController", 
    "_GraphicsOptimizationManager__removeWindowListeners", 
    "fini", 
    "init", 
    "switchOptimizationEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__addWindowListeners

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__handleGuiVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__invalidateRectangles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__isOptimizationAvailable

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__isOptimizationEnabled

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onAppResolutionChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowPositionChanged

- Kind: method
- Signature: (self, uniqueID, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "x", 
      "y"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowShowingStatusChanged

- Kind: method
- Signature: (self, uniqueID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowSizeChanged

- Kind: method
- Signature: (self, uniqueID, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__removeWindowListeners

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GraphicsOptimizationManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GraphicsOptimizationManager.init

- Kind: method
- Signature: (self, windowsManager, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "windowsManager", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GraphicsOptimizationManager.switchOptimizationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GuiApplication

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_GuiApplication__instance", 
    "_setServerTimeCallback", 
    "destroy", 
    "formatters", 
    "getInstance", 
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

### gui.impl.gui_loader.GuiApplication._setServerTimeCallback

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GuiApplication", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_application.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GuiApplication.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GuiApplication", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_application.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GuiApplication.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

### gui.impl.gui_loader.GuiApplication.getInstance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GuiApplication", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_application.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GuiApplication.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GuiApplication", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_application.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GuiApplication.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

### gui.impl.gui_loader.GuiApplication.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

### gui.impl.gui_loader.GuiApplication.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

### gui.impl.gui_loader.GuiApplication.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

### gui.impl.gui_loader.GuiApplication.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

### gui.impl.gui_loader.GuiApplication.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

### gui.impl.gui_loader.GuiApplication.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

### gui.impl.gui_loader.GuiEntitiesFactories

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

### gui.impl.gui_loader.GuiEntitiesFactories.addSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories", 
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

### gui.impl.gui_loader.GuiEntitiesFactories.clearSettings

- Kind: method
- Signature: (self, aliases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories", 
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

### gui.impl.gui_loader.GuiEntitiesFactories.factory

- Kind: method
- Signature: (self, alias, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories", 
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

### gui.impl.gui_loader.GuiEntitiesFactories.getAliasByEvent

- Kind: method
- Signature: (self, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories", 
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

### gui.impl.gui_loader.GuiEntitiesFactories.getSettings

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories", 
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

### gui.impl.gui_loader.GuiEntitiesFactories.initSettings

- Kind: method
- Signature: (self, settingsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories", 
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

### gui.impl.gui_loader.GuiEntitiesFactories.initialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories", 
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

### gui.impl.gui_loader.GuiEntitiesFactories.makeShowPopoverEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories", 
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

### gui.impl.gui_loader.GuiEntitiesFactories.removeSettings

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories", 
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

### gui.impl.gui_loader.GuiLoader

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
    "skeletons.gui.impl.IGuiLoader"
  ]
}

### gui.impl.gui_loader.GuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

### gui.impl.gui_loader.GuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_loader.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

### gui.impl.gui_loader.GuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.GuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_loader.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_loader.GuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

### gui.impl.gui_loader.GuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

### gui.impl.gui_loader.GuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

### gui.impl.gui_loader.GuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

### gui.impl.gui_loader.GuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

### gui.impl.gui_loader.GuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

### gui.impl.gui_loader.GuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

### gui.impl.gui_loader.IGuiLoader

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

### gui.impl.gui_loader.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

### gui.impl.gui_loader.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.IGuiLoader", 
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

### gui.impl.gui_loader.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

### gui.impl.gui_loader.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_loader.IGuiLoader", 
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

### gui.impl.gui_loader.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

### gui.impl.gui_loader.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

### gui.impl.gui_loader.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

### gui.impl.gui_loader.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

### gui.impl.gui_loader.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

### gui.impl.gui_loader.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

### gui.impl.gui_loader.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.gui_loader.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__addWindowListeners (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__handleGuiVisibility (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__invalidateRectangles (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__isOptimizationAvailable (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__isOptimizationEnabled (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onAppResolutionChanged (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onSettingsChanged (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowPositionChanged (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowShowingStatusChanged (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowSizeChanged (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__removeWindowListeners (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.gui_loader.GraphicsOptimizationManager.fini (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.gui_loader.GraphicsOptimizationManager.init (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.gui_loader.GraphicsOptimizationManager.switchOptimizationEnabled (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gui_loader.GuiApplication — DECLARES_METHOD → gui.impl.gui_loader.GuiApplication._setServerTimeCallback (Runtime class dictionary)
- gui.impl.gui_loader.GuiApplication — DECLARES_METHOD → gui.impl.gui_loader.GuiApplication.destroy (Runtime class dictionary)
- gui.impl.gui_loader.GuiApplication — DECLARES_METHOD → gui.impl.gui_loader.GuiApplication.getInstance (Runtime class dictionary)
- gui.impl.gui_loader.GuiApplication — DECLARES_METHOD → gui.impl.gui_loader.GuiApplication.init (Runtime class dictionary)
- gui.impl.gui_loader.GuiApplication — DECLARES_PROPERTY → gui.impl.gui_loader.GuiApplication.formatters (Runtime property descriptor)
- gui.impl.gui_loader.GuiApplication — DECLARES_PROPERTY → gui.impl.gui_loader.GuiApplication.layoutManager (Runtime property descriptor)
- gui.impl.gui_loader.GuiApplication — DECLARES_PROPERTY → gui.impl.gui_loader.GuiApplication.resourceManager (Runtime property descriptor)
- gui.impl.gui_loader.GuiApplication — DECLARES_PROPERTY → gui.impl.gui_loader.GuiApplication.scale (Runtime property descriptor)
- gui.impl.gui_loader.GuiApplication — DECLARES_PROPERTY → gui.impl.gui_loader.GuiApplication.systemLocale (Runtime property descriptor)
- gui.impl.gui_loader.GuiApplication — DECLARES_PROPERTY → gui.impl.gui_loader.GuiApplication.tutorial (Runtime property descriptor)
- gui.impl.gui_loader.GuiApplication — DECLARES_PROPERTY → gui.impl.gui_loader.GuiApplication.uiLogger (Runtime property descriptor)
- gui.impl.gui_loader.GuiApplication — DECLARES_PROPERTY → gui.impl.gui_loader.GuiApplication.windowsManager (Runtime property descriptor)
- gui.impl.gui_loader.GuiApplication — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gui_loader.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_loader.GuiEntitiesFactories.addSettings (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_loader.GuiEntitiesFactories.clearSettings (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_loader.GuiEntitiesFactories.factory (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_loader.GuiEntitiesFactories.getAliasByEvent (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_loader.GuiEntitiesFactories.getSettings (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_loader.GuiEntitiesFactories.initSettings (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_loader.GuiEntitiesFactories.initialize (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_loader.GuiEntitiesFactories.makeShowPopoverEvent (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories — DECLARES_METHOD → gui.impl.gui_loader.GuiEntitiesFactories.removeSettings (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gui_loader.GuiLoader — DECLARES_METHOD → gui.impl.gui_loader.GuiLoader.fini (Runtime class dictionary)
- gui.impl.gui_loader.GuiLoader — DECLARES_METHOD → gui.impl.gui_loader.GuiLoader.init (Runtime class dictionary)
- gui.impl.gui_loader.GuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.GuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.GuiLoader.formatters (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.GuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.GuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.GuiLoader.scale (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.GuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.GuiLoader.tutorial (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.GuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.GuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader — INHERITS → skeletons.gui.impl.IGuiLoader (Runtime class __bases__)
- gui.impl.gui_loader.IGuiLoader — DECLARES_METHOD → gui.impl.gui_loader.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.gui_loader.IGuiLoader — DECLARES_METHOD → gui.impl.gui_loader.IGuiLoader.init (Runtime class dictionary)
- gui.impl.gui_loader.IGuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader — DECLARES_PROPERTY → gui.impl.gui_loader.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gui_loader — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:04Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 63 relationships.
