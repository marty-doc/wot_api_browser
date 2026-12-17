# gui.impl.pub.window_loader_controller runtime API

- Module: gui.impl.pub.window_loader_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:14Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gui.impl.pub.window_loader_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IGuiLoader", 
    "IWindowLoaderController", 
    "Waiting", 
    "WindowFlags", 
    "WindowLoaderController", 
    "WindowStatus", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

### gui.impl.pub.window_loader_controller.IGuiLoader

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

### gui.impl.pub.window_loader_controller.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_loader_controller.IGuiLoader"
}

### gui.impl.pub.window_loader_controller.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.IGuiLoader", 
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

### gui.impl.pub.window_loader_controller.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_loader_controller.IGuiLoader"
}

### gui.impl.pub.window_loader_controller.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.IGuiLoader", 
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

### gui.impl.pub.window_loader_controller.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_loader_controller.IGuiLoader"
}

### gui.impl.pub.window_loader_controller.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_loader_controller.IGuiLoader"
}

### gui.impl.pub.window_loader_controller.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_loader_controller.IGuiLoader"
}

### gui.impl.pub.window_loader_controller.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_loader_controller.IGuiLoader"
}

### gui.impl.pub.window_loader_controller.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_loader_controller.IGuiLoader"
}

### gui.impl.pub.window_loader_controller.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_loader_controller.IGuiLoader"
}

### gui.impl.pub.window_loader_controller.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_loader_controller.IGuiLoader"
}

### gui.impl.pub.window_loader_controller.IWindowLoaderController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.pub.window_loader_controller.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.window_loader_controller.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.window_loader_controller.WindowLoaderController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_WindowLoaderController__callbackID", 
    "_WindowLoaderController__gui", 
    "_WindowLoaderController__isWaitingShown", 
    "_WindowLoaderController__loadingWindows", 
    "_WindowLoaderController__onDAAPIContentLoaded", 
    "_WindowLoaderController__triggerWaiting", 
    "_WindowLoaderController__windowStatusChanged", 
    "fini", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.impl.IWindowLoaderController"
  ]
}

### gui.impl.pub.window_loader_controller.WindowLoaderController._WindowLoaderController__onDAAPIContentLoaded

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.WindowLoaderController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_loader_controller.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.WindowLoaderController._WindowLoaderController__triggerWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.WindowLoaderController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_loader_controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.WindowLoaderController._WindowLoaderController__windowStatusChanged

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.WindowLoaderController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_loader_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.WindowLoaderController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.WindowLoaderController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_loader_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.WindowLoaderController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.window_loader_controller.WindowLoaderController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_loader_controller.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.window_loader_controller.WindowStatus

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

### gui.impl.pub.window_loader_controller._logger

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

- gui.impl.pub.window_loader_controller.IGuiLoader — DECLARES_METHOD → gui.impl.pub.window_loader_controller.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.IGuiLoader — DECLARES_METHOD → gui.impl.pub.window_loader_controller.IGuiLoader.init (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.window_loader_controller.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.pub.window_loader_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.window_loader_controller.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.pub.window_loader_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.window_loader_controller.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.pub.window_loader_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.window_loader_controller.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.pub.window_loader_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.window_loader_controller.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.pub.window_loader_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.window_loader_controller.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.pub.window_loader_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.window_loader_controller.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.pub.window_loader_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.window_loader_controller.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.pub.window_loader_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.window_loader_controller.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.pub.window_loader_controller.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.window_loader_controller.IWindowLoaderController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.pub.window_loader_controller.Waiting — DECLARES_METHOD → gui.impl.pub.window_loader_controller.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.Waiting — DECLARES_METHOD → gui.impl.pub.window_loader_controller.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.Waiting — DECLARES_METHOD → gui.impl.pub.window_loader_controller.Waiting.close (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.Waiting — DECLARES_METHOD → gui.impl.pub.window_loader_controller.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.Waiting — DECLARES_METHOD → gui.impl.pub.window_loader_controller.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.Waiting — DECLARES_METHOD → gui.impl.pub.window_loader_controller.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.Waiting — DECLARES_METHOD → gui.impl.pub.window_loader_controller.Waiting.hide (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.Waiting — DECLARES_METHOD → gui.impl.pub.window_loader_controller.Waiting.isOpened (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.Waiting — DECLARES_METHOD → gui.impl.pub.window_loader_controller.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.Waiting — DECLARES_METHOD → gui.impl.pub.window_loader_controller.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.Waiting — DECLARES_METHOD → gui.impl.pub.window_loader_controller.Waiting.isVisible (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.Waiting — DECLARES_METHOD → gui.impl.pub.window_loader_controller.Waiting.resume (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.Waiting — DECLARES_METHOD → gui.impl.pub.window_loader_controller.Waiting.rollback (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.Waiting — DECLARES_METHOD → gui.impl.pub.window_loader_controller.Waiting.show (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.Waiting — DECLARES_METHOD → gui.impl.pub.window_loader_controller.Waiting.snapshort (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.Waiting — DECLARES_METHOD → gui.impl.pub.window_loader_controller.Waiting.suspend (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.window_loader_controller.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.window_loader_controller.WindowLoaderController — DECLARES_METHOD → gui.impl.pub.window_loader_controller.WindowLoaderController._WindowLoaderController__onDAAPIContentLoaded (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.WindowLoaderController — DECLARES_METHOD → gui.impl.pub.window_loader_controller.WindowLoaderController._WindowLoaderController__triggerWaiting (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.WindowLoaderController — DECLARES_METHOD → gui.impl.pub.window_loader_controller.WindowLoaderController._WindowLoaderController__windowStatusChanged (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.WindowLoaderController — DECLARES_METHOD → gui.impl.pub.window_loader_controller.WindowLoaderController.fini (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.WindowLoaderController — DECLARES_METHOD → gui.impl.pub.window_loader_controller.WindowLoaderController.init (Runtime class dictionary)
- gui.impl.pub.window_loader_controller.WindowLoaderController — INHERITS → skeletons.gui.impl.IWindowLoaderController (Runtime class __bases__)
- gui.impl.pub.window_loader_controller.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.window_loader_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.pub.window_loader_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.pub.window_loader_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:14Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 41 relationships.
