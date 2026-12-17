# gui.Scaleform.framework.entities.inject_component_adaptor runtime API

- Module: gui.Scaleform.framework.entities.inject_component_adaptor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:22Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.entities.inject_component_adaptor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "IGuiLoader", 
    "InjectComponentAdaptor", 
    "InjectComponentMeta", 
    "ViewFlags", 
    "ViewStatus", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "hasAliveInject", 
    "logging", 
    "typing", 
    "wraps"
  ]
}

### gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader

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

### gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader"
}

### gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader", 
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

### gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader"
}

### gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader", 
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

### gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader"
}

### gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader"
}

### gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader"
}

### gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader"
}

### gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader"
}

### gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader"
}

### gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader"
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._createInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._destroyInjected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._injectView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor.getInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "alias"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_setPlaceIdS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentMeta.as_setPlaceIdS

- Kind: method
- Signature: (self, placeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "placeId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/InjectComponentMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.inject_component_adaptor.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.entities.inject_component_adaptor.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.inject_component_adaptor.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.inject_component_adaptor.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.entities.inject_component_adaptor._logger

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

### gui.Scaleform.framework.entities.inject_component_adaptor.hasAliveInject

- Kind: function
- Signature: (deadUnexpected=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "deadUnexpected"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.inject_component_adaptor.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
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

- gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.inject_component_adaptor.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor — INHERITS → gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentMeta.as_setPlaceIdS (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.entities.inject_component_adaptor.ViewFlags — DECLARES_METHOD → gui.Scaleform.framework.entities.inject_component_adaptor.ViewFlags.getViewType (Runtime class dictionary)
- gui.Scaleform.framework.entities.inject_component_adaptor.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.entities.inject_component_adaptor.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.entities.inject_component_adaptor — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.entities.inject_component_adaptor — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.framework.entities.inject_component_adaptor — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.framework.entities.inject_component_adaptor — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:22Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 36 relationships.
