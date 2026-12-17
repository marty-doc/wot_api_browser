# gui.Scaleform.framework.entities.wulf_adapter runtime API

- Module: gui.Scaleform.framework.entities.wulf_adapter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:25Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.entities.wulf_adapter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "Event", 
    "EventManager", 
    "ShowingStatus", 
    "ViewKey", 
    "WindowImpl", 
    "WindowLayer", 
    "WindowStatus", 
    "WulfPackageLayoutAdapter", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing"
  ]
}

### gui.Scaleform.framework.entities.wulf_adapter.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.Scaleform.framework.entities.wulf_adapter.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.wulf_adapter.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.wulf_adapter.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.wulf_adapter.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.EventManager"
}

### gui.Scaleform.framework.entities.wulf_adapter.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.wulf_adapter.ShowingStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HIDDEN", 
    "HIDING", 
    "SHOWING", 
    "SHOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.framework.entities.wulf_adapter.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl"
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl"
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowLayer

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

### gui.Scaleform.framework.entities.wulf_adapter.WindowStatus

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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter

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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.initWindow

- Kind: method
- Signature: (self, windowClass, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.isCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.isDisposed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.setParentWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.shoudBeWrapped

- Kind: method
- Signature: (cls, windowClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.validate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter", 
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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.entities.wulf_adapter._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.framework.entities.wulf_adapter.EventManager — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.EventManager.clear (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.EventManager — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.EventManager.register (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.EventManager — DECLARES_PROPERTY → gui.Scaleform.framework.entities.wulf_adapter.EventManager.hasAnyListener (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.wulf_adapter.Event — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.Event.clear (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.Scaleform.framework.entities.wulf_adapter.ShowingStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.framework.entities.wulf_adapter.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WindowImpl._onClosed (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WindowImpl._onMinimize (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.cascade (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.center (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.move (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl — DECLARES_PROPERTY → gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.area (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl — DECLARES_PROPERTY → gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.windowModel (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.Scaleform.framework.entities.wulf_adapter.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.entities.wulf_adapter.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.create (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.destroy (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.getParentWindow (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.initWindow (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.isCreated (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.isDisposed (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.isViewModal (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.load (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.setEnvironment (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.setParentWindow (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.setSettings (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.setUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.shoudBeWrapped (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.validate (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.alias (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.content (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.key (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.layer (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.settings (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.uniqueName (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.viewScope (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.wulf_adapter — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.entities.wulf_adapter — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.framework.entities.wulf_adapter — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.framework.entities.wulf_adapter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:25Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 54 relationships.
