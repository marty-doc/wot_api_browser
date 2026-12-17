# frameworks.wulf.gui_application runtime API

- Module: frameworks.wulf.gui_application
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:50Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### frameworks.wulf.gui_application

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Formatters", 
    "GuiApplication", 
    "LayoutManager", 
    "PyGuiApplication", 
    "ResourceManager", 
    "Tutorial", 
    "UILogger", 
    "WindowsManager", 
    "absolute_import", 
    "time_utils", 
    "typing"
  ]
}

### frameworks.wulf.gui_application.Formatters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "caseMap", 
    "create", 
    "destroy", 
    "getDateFormat", 
    "getNumberFormat", 
    "getRealFormat", 
    "getTimeFormat"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.gui_application.Formatters.caseMap

- Kind: method
- Signature: (self, value, caseType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.Formatters", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "caseType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/formatters.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.Formatters.create

- Kind: method
- Signature: (cls, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.Formatters", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/formatters.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.Formatters.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.Formatters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/formatters.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.Formatters.getDateFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.Formatters", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "formatType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/formatters.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.Formatters.getNumberFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.Formatters", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "formatType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/formatters.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.Formatters.getRealFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.Formatters", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "value", 
      "formatType", 
      "fractionLen"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/frameworks/wulf/formatters.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.Formatters.getTimeFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.Formatters", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "formatType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/formatters.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.GuiApplication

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

### frameworks.wulf.gui_application.GuiApplication._setServerTimeCallback

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.GuiApplication", 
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

### frameworks.wulf.gui_application.GuiApplication.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.GuiApplication", 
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

### frameworks.wulf.gui_application.GuiApplication.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

### frameworks.wulf.gui_application.GuiApplication.getInstance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.GuiApplication", 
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

### frameworks.wulf.gui_application.GuiApplication.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.GuiApplication", 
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

### frameworks.wulf.gui_application.GuiApplication.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

### frameworks.wulf.gui_application.GuiApplication.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

### frameworks.wulf.gui_application.GuiApplication.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

### frameworks.wulf.gui_application.GuiApplication.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

### frameworks.wulf.gui_application.GuiApplication.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

### frameworks.wulf.gui_application.GuiApplication.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

### frameworks.wulf.gui_application.GuiApplication.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

### frameworks.wulf.gui_application.LayoutManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "create", 
    "createAbsoluteLayout", 
    "destroy", 
    "destroyLayouts", 
    "getLayoutByName"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.gui_application.LayoutManager.create

- Kind: method
- Signature: (cls, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.LayoutManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/layout_manager.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.LayoutManager.createAbsoluteLayout

- Kind: method
- Signature: (self, appNS, layoutName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.LayoutManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "layoutName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/layout_manager.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.LayoutManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.LayoutManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/layout_manager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.LayoutManager.destroyLayouts

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.LayoutManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/layout_manager.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.LayoutManager.getLayoutByName

- Kind: method
- Signature: (self, appNS, layoutName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.LayoutManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "layoutName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/layout_manager.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.PyGuiApplication

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "destroy", 
    "formatters", 
    "initialize", 
    "isInitialized", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "setServerTimeCallback", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### frameworks.wulf.gui_application.PyGuiApplication.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: _wulf.PyGuiApplication) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "destroy(self: _wulf.PyGuiApplication) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.gui_application.PyGuiApplication.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

### frameworks.wulf.gui_application.PyGuiApplication.initialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

initialize(self: _wulf.PyGuiApplication) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "initialize(self: _wulf.PyGuiApplication) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.gui_application.PyGuiApplication.isInitialized

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isInitialized(self: _wulf.PyGuiApplication) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isInitialized(self: _wulf.PyGuiApplication) -> bool\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.gui_application.PyGuiApplication.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

### frameworks.wulf.gui_application.PyGuiApplication.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

### frameworks.wulf.gui_application.PyGuiApplication.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

### frameworks.wulf.gui_application.PyGuiApplication.setServerTimeCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setServerTimeCallback(self: _wulf.PyGuiApplication, arg0: Callable[[], float]) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setServerTimeCallback(self: _wulf.PyGuiApplication, arg0: Callable[[], float]) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.gui_application.PyGuiApplication.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

### frameworks.wulf.gui_application.PyGuiApplication.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

### frameworks.wulf.gui_application.PyGuiApplication.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

### frameworks.wulf.gui_application.ResourceManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "destroy", 
    "getImagePath", 
    "getRootNode", 
    "getSoundEffectId", 
    "getTranslatedText"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.gui_application.ResourceManager.create

- Kind: method
- Signature: (cls, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.ResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/resource_manager.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.ResourceManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.ResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/resource_manager.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.ResourceManager.getImagePath

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.ResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/resource_manager.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.ResourceManager.getRootNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.ResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/resource_manager.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.ResourceManager.getSoundEffectId

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.ResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/resource_manager.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.ResourceManager.getTranslatedText

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.ResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/resource_manager.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.Tutorial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "create", 
    "destroy", 
    "getModel"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.gui_application.Tutorial.create

- Kind: method
- Signature: (cls, proxy, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.Tutorial", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "proxy", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/tutorial.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.Tutorial.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/tutorial.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.Tutorial.getModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.Tutorial", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/tutorial.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.UILogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "create", 
    "destroy", 
    "getModel"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.gui_application.UILogger.create

- Kind: method
- Signature: (cls, proxy, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.UILogger", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "proxy", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/ui_logger.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.UILogger.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.UILogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/ui_logger.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.UILogger.getModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.UILogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/ui_logger.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.WindowsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_WindowsManager__eManager", 
    "_cViewStatusChangedEvent", 
    "_cWindowShowingStatusChangedEvent", 
    "_cWindowStatusChangedEvent", 
    "addWindowsArea", 
    "create", 
    "destroy", 
    "findViews", 
    "findWindows", 
    "getMainWindow", 
    "getView", 
    "getViewByLayoutID", 
    "getViewsByLayout", 
    "getWindow", 
    "getWindowsArea", 
    "loadView", 
    "onViewStatusChanged", 
    "onWindowShowingStatusChanged", 
    "onWindowStatusChanged", 
    "removeWindowsArea"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.gui_application.WindowsManager._cViewStatusChangedEvent

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_manager.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.WindowsManager._cWindowShowingStatusChangedEvent

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_manager.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.WindowsManager._cWindowStatusChangedEvent

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_manager.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.WindowsManager.addWindowsArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_manager.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.WindowsManager.create

- Kind: method
- Signature: (cls, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_manager.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.WindowsManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_manager.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.WindowsManager.findViews

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_manager.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.WindowsManager.findWindows

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_manager.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.WindowsManager.getMainWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_manager.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.WindowsManager.getView

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_manager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.WindowsManager.getViewByLayoutID

- Kind: method
- Signature: (self, layoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_manager.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.WindowsManager.getViewsByLayout

- Kind: method
- Signature: (self, layoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_manager.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.WindowsManager.getWindow

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_manager.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.WindowsManager.getWindowsArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_manager.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_application.WindowsManager.loadView

- Kind: method
- Signature: (self, layoutID, viewClass, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layoutID", 
      "viewClass"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_manager.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frameworks.wulf.gui_application.WindowsManager.removeWindowsArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_manager.py", 
    "first_line": 167, 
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

- frameworks.wulf.gui_application.Formatters — DECLARES_METHOD → frameworks.wulf.gui_application.Formatters.caseMap (Runtime class dictionary)
- frameworks.wulf.gui_application.Formatters — DECLARES_METHOD → frameworks.wulf.gui_application.Formatters.create (Runtime class dictionary)
- frameworks.wulf.gui_application.Formatters — DECLARES_METHOD → frameworks.wulf.gui_application.Formatters.destroy (Runtime class dictionary)
- frameworks.wulf.gui_application.Formatters — DECLARES_METHOD → frameworks.wulf.gui_application.Formatters.getDateFormat (Runtime class dictionary)
- frameworks.wulf.gui_application.Formatters — DECLARES_METHOD → frameworks.wulf.gui_application.Formatters.getNumberFormat (Runtime class dictionary)
- frameworks.wulf.gui_application.Formatters — DECLARES_METHOD → frameworks.wulf.gui_application.Formatters.getRealFormat (Runtime class dictionary)
- frameworks.wulf.gui_application.Formatters — DECLARES_METHOD → frameworks.wulf.gui_application.Formatters.getTimeFormat (Runtime class dictionary)
- frameworks.wulf.gui_application.Formatters — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.gui_application.GuiApplication — DECLARES_METHOD → frameworks.wulf.gui_application.GuiApplication._setServerTimeCallback (Runtime class dictionary)
- frameworks.wulf.gui_application.GuiApplication — DECLARES_METHOD → frameworks.wulf.gui_application.GuiApplication.destroy (Runtime class dictionary)
- frameworks.wulf.gui_application.GuiApplication — DECLARES_METHOD → frameworks.wulf.gui_application.GuiApplication.getInstance (Runtime class dictionary)
- frameworks.wulf.gui_application.GuiApplication — DECLARES_METHOD → frameworks.wulf.gui_application.GuiApplication.init (Runtime class dictionary)
- frameworks.wulf.gui_application.GuiApplication — DECLARES_PROPERTY → frameworks.wulf.gui_application.GuiApplication.formatters (Runtime property descriptor)
- frameworks.wulf.gui_application.GuiApplication — DECLARES_PROPERTY → frameworks.wulf.gui_application.GuiApplication.layoutManager (Runtime property descriptor)
- frameworks.wulf.gui_application.GuiApplication — DECLARES_PROPERTY → frameworks.wulf.gui_application.GuiApplication.resourceManager (Runtime property descriptor)
- frameworks.wulf.gui_application.GuiApplication — DECLARES_PROPERTY → frameworks.wulf.gui_application.GuiApplication.scale (Runtime property descriptor)
- frameworks.wulf.gui_application.GuiApplication — DECLARES_PROPERTY → frameworks.wulf.gui_application.GuiApplication.systemLocale (Runtime property descriptor)
- frameworks.wulf.gui_application.GuiApplication — DECLARES_PROPERTY → frameworks.wulf.gui_application.GuiApplication.tutorial (Runtime property descriptor)
- frameworks.wulf.gui_application.GuiApplication — DECLARES_PROPERTY → frameworks.wulf.gui_application.GuiApplication.uiLogger (Runtime property descriptor)
- frameworks.wulf.gui_application.GuiApplication — DECLARES_PROPERTY → frameworks.wulf.gui_application.GuiApplication.windowsManager (Runtime property descriptor)
- frameworks.wulf.gui_application.GuiApplication — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.gui_application.LayoutManager — DECLARES_METHOD → frameworks.wulf.gui_application.LayoutManager.create (Runtime class dictionary)
- frameworks.wulf.gui_application.LayoutManager — DECLARES_METHOD → frameworks.wulf.gui_application.LayoutManager.createAbsoluteLayout (Runtime class dictionary)
- frameworks.wulf.gui_application.LayoutManager — DECLARES_METHOD → frameworks.wulf.gui_application.LayoutManager.destroy (Runtime class dictionary)
- frameworks.wulf.gui_application.LayoutManager — DECLARES_METHOD → frameworks.wulf.gui_application.LayoutManager.destroyLayouts (Runtime class dictionary)
- frameworks.wulf.gui_application.LayoutManager — DECLARES_METHOD → frameworks.wulf.gui_application.LayoutManager.getLayoutByName (Runtime class dictionary)
- frameworks.wulf.gui_application.LayoutManager — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.gui_application.PyGuiApplication — DECLARES_METHOD → frameworks.wulf.gui_application.PyGuiApplication.destroy (Runtime class dictionary)
- frameworks.wulf.gui_application.PyGuiApplication — DECLARES_METHOD → frameworks.wulf.gui_application.PyGuiApplication.initialize (Runtime class dictionary)
- frameworks.wulf.gui_application.PyGuiApplication — DECLARES_METHOD → frameworks.wulf.gui_application.PyGuiApplication.isInitialized (Runtime class dictionary)
- frameworks.wulf.gui_application.PyGuiApplication — DECLARES_METHOD → frameworks.wulf.gui_application.PyGuiApplication.setServerTimeCallback (Runtime class dictionary)
- frameworks.wulf.gui_application.PyGuiApplication — DECLARES_PROPERTY → frameworks.wulf.gui_application.PyGuiApplication.formatters (Runtime property descriptor)
- frameworks.wulf.gui_application.PyGuiApplication — DECLARES_PROPERTY → frameworks.wulf.gui_application.PyGuiApplication.layoutManager (Runtime property descriptor)
- frameworks.wulf.gui_application.PyGuiApplication — DECLARES_PROPERTY → frameworks.wulf.gui_application.PyGuiApplication.resourceManager (Runtime property descriptor)
- frameworks.wulf.gui_application.PyGuiApplication — DECLARES_PROPERTY → frameworks.wulf.gui_application.PyGuiApplication.scale (Runtime property descriptor)
- frameworks.wulf.gui_application.PyGuiApplication — DECLARES_PROPERTY → frameworks.wulf.gui_application.PyGuiApplication.tutorial (Runtime property descriptor)
- frameworks.wulf.gui_application.PyGuiApplication — DECLARES_PROPERTY → frameworks.wulf.gui_application.PyGuiApplication.uiLogger (Runtime property descriptor)
- frameworks.wulf.gui_application.PyGuiApplication — DECLARES_PROPERTY → frameworks.wulf.gui_application.PyGuiApplication.windowsManager (Runtime property descriptor)
- frameworks.wulf.gui_application.PyGuiApplication — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.gui_application.ResourceManager — DECLARES_METHOD → frameworks.wulf.gui_application.ResourceManager.create (Runtime class dictionary)
- frameworks.wulf.gui_application.ResourceManager — DECLARES_METHOD → frameworks.wulf.gui_application.ResourceManager.destroy (Runtime class dictionary)
- frameworks.wulf.gui_application.ResourceManager — DECLARES_METHOD → frameworks.wulf.gui_application.ResourceManager.getImagePath (Runtime class dictionary)
- frameworks.wulf.gui_application.ResourceManager — DECLARES_METHOD → frameworks.wulf.gui_application.ResourceManager.getRootNode (Runtime class dictionary)
- frameworks.wulf.gui_application.ResourceManager — DECLARES_METHOD → frameworks.wulf.gui_application.ResourceManager.getSoundEffectId (Runtime class dictionary)
- frameworks.wulf.gui_application.ResourceManager — DECLARES_METHOD → frameworks.wulf.gui_application.ResourceManager.getTranslatedText (Runtime class dictionary)
- frameworks.wulf.gui_application.ResourceManager — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.gui_application.Tutorial — DECLARES_METHOD → frameworks.wulf.gui_application.Tutorial.create (Runtime class dictionary)
- frameworks.wulf.gui_application.Tutorial — DECLARES_METHOD → frameworks.wulf.gui_application.Tutorial.destroy (Runtime class dictionary)
- frameworks.wulf.gui_application.Tutorial — DECLARES_METHOD → frameworks.wulf.gui_application.Tutorial.getModel (Runtime class dictionary)
- frameworks.wulf.gui_application.Tutorial — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.gui_application.UILogger — DECLARES_METHOD → frameworks.wulf.gui_application.UILogger.create (Runtime class dictionary)
- frameworks.wulf.gui_application.UILogger — DECLARES_METHOD → frameworks.wulf.gui_application.UILogger.destroy (Runtime class dictionary)
- frameworks.wulf.gui_application.UILogger — DECLARES_METHOD → frameworks.wulf.gui_application.UILogger.getModel (Runtime class dictionary)
- frameworks.wulf.gui_application.UILogger — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.gui_application.WindowsManager — DECLARES_METHOD → frameworks.wulf.gui_application.WindowsManager._cViewStatusChangedEvent (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager — DECLARES_METHOD → frameworks.wulf.gui_application.WindowsManager._cWindowShowingStatusChangedEvent (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager — DECLARES_METHOD → frameworks.wulf.gui_application.WindowsManager._cWindowStatusChangedEvent (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager — DECLARES_METHOD → frameworks.wulf.gui_application.WindowsManager.addWindowsArea (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager — DECLARES_METHOD → frameworks.wulf.gui_application.WindowsManager.create (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager — DECLARES_METHOD → frameworks.wulf.gui_application.WindowsManager.destroy (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager — DECLARES_METHOD → frameworks.wulf.gui_application.WindowsManager.findViews (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager — DECLARES_METHOD → frameworks.wulf.gui_application.WindowsManager.findWindows (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager — DECLARES_METHOD → frameworks.wulf.gui_application.WindowsManager.getMainWindow (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager — DECLARES_METHOD → frameworks.wulf.gui_application.WindowsManager.getView (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager — DECLARES_METHOD → frameworks.wulf.gui_application.WindowsManager.getViewByLayoutID (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager — DECLARES_METHOD → frameworks.wulf.gui_application.WindowsManager.getViewsByLayout (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager — DECLARES_METHOD → frameworks.wulf.gui_application.WindowsManager.getWindow (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager — DECLARES_METHOD → frameworks.wulf.gui_application.WindowsManager.getWindowsArea (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager — DECLARES_METHOD → frameworks.wulf.gui_application.WindowsManager.loadView (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager — DECLARES_METHOD → frameworks.wulf.gui_application.WindowsManager.removeWindowsArea (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.gui_application — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- frameworks.wulf.gui_application — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:50Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 73 relationships.
