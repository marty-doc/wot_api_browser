# gui.Scaleform.framework.managers.view_lifecycle_watcher runtime API

- Module: gui.Scaleform.framework.managers.view_lifecycle_watcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:34Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.managers.view_lifecycle_watcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IViewLifecycleHandler", 
    "ViewLifecycleWatcher", 
    "absolute_import", 
    "weakref"
  ]
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "monitoredViewKeys", 
    "onViewAlreadyCreated", 
    "onViewAlreadyLoaded", 
    "onViewCreated", 
    "onViewDestroyed", 
    "onViewLoaded", 
    "onViewLoading"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.monitoredViewKeys

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler"
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewAlreadyCreated

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewAlreadyLoaded

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewCreated

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewDestroyed

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewLoaded

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewLoading

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ViewLifecycleWatcher__onViewCreated", 
    "_ViewLifecycleWatcher__onViewDisposed", 
    "_ViewLifecycleWatcher__onViewLoaded", 
    "_ViewLifecycleWatcher__onViewLoading", 
    "_ViewLifecycleWatcher__subscribeOnViewEvents", 
    "_ViewLifecycleWatcher__unsubscribeFromViewEvents", 
    "monitoredViewKeys", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewCreated

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewDisposed

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoaded

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoading

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__subscribeOnViewEvents

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__unsubscribeFromViewEvents

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher.monitoredViewKeys

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher"
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher.start

- Kind: method
- Signature: (self, containerManager, handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "containerManager", 
      "handlers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 136, 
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

- gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewAlreadyCreated (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewAlreadyLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewCreated (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewDestroyed (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewLoading (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler — DECLARES_PROPERTY → gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.monitoredViewKeys (Runtime property descriptor)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher — DECLARES_METHOD → gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewCreated (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher — DECLARES_METHOD → gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewDisposed (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher — DECLARES_METHOD → gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher — DECLARES_METHOD → gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoading (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher — DECLARES_METHOD → gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__subscribeOnViewEvents (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher — DECLARES_METHOD → gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__unsubscribeFromViewEvents (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher — DECLARES_METHOD → gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher.start (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher — DECLARES_METHOD → gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher.stop (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher — DECLARES_PROPERTY → gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher.monitoredViewKeys (Runtime property descriptor)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.view_lifecycle_watcher — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:34Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 19 relationships.
