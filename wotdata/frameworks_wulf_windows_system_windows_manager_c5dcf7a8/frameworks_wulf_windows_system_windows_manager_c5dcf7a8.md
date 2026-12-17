# frameworks.wulf.windows_system.windows_manager runtime API

- Module: frameworks.wulf.windows_system.windows_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:56Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### frameworks.wulf.windows_system.windows_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Event", 
    "PyObjectEntity", 
    "WindowsArea", 
    "WindowsManager", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing"
  ]
}

### frameworks.wulf.windows_system.windows_manager.PyObjectEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PyObjectEntity__cppObject", 
    "_bind", 
    "_unbind", 
    "bind", 
    "isBound", 
    "proxy", 
    "unbind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks.wulf.windows_system.windows_manager.PyObjectEntity._bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.PyObjectEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cppObject"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_manager.PyObjectEntity._unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.PyObjectEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_manager.PyObjectEntity.bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.PyObjectEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cppObject"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_manager.PyObjectEntity.isBound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.PyObjectEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_manager.PyObjectEntity.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_manager.PyObjectEntity"
}

### frameworks.wulf.windows_system.windows_manager.PyObjectEntity.unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.PyObjectEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_manager.WindowsArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addWindow", 
    "areaID", 
    "cascade", 
    "center", 
    "getFirstWindow", 
    "getLastWindow", 
    "getNextNeighbor", 
    "getPreviousNeighbor", 
    "move", 
    "removeWindow"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.windows_system.windows_manager.WindowsArea.addWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_manager.WindowsArea.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsArea"
}

### frameworks.wulf.windows_system.windows_manager.WindowsArea.cascade

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_manager.WindowsArea.center

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_manager.WindowsArea.getFirstWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsArea", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_manager.WindowsArea.getLastWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsArea", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_manager.WindowsArea.getNextNeighbor

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_manager.WindowsArea.getPreviousNeighbor

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_manager.WindowsArea.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsArea", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "window", 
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
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_manager.WindowsArea.removeWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_manager.WindowsManager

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

### frameworks.wulf.windows_system.windows_manager.WindowsManager._cViewStatusChangedEvent

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsManager", 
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

### frameworks.wulf.windows_system.windows_manager.WindowsManager._cWindowShowingStatusChangedEvent

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsManager", 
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

### frameworks.wulf.windows_system.windows_manager.WindowsManager._cWindowStatusChangedEvent

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsManager", 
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

### frameworks.wulf.windows_system.windows_manager.WindowsManager.addWindowsArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsManager", 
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

### frameworks.wulf.windows_system.windows_manager.WindowsManager.create

- Kind: method
- Signature: (cls, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsManager", 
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

### frameworks.wulf.windows_system.windows_manager.WindowsManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsManager", 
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

### frameworks.wulf.windows_system.windows_manager.WindowsManager.findViews

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsManager", 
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

### frameworks.wulf.windows_system.windows_manager.WindowsManager.findWindows

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsManager", 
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

### frameworks.wulf.windows_system.windows_manager.WindowsManager.getMainWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsManager", 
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

### frameworks.wulf.windows_system.windows_manager.WindowsManager.getView

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsManager", 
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

### frameworks.wulf.windows_system.windows_manager.WindowsManager.getViewByLayoutID

- Kind: method
- Signature: (self, layoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsManager", 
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

### frameworks.wulf.windows_system.windows_manager.WindowsManager.getViewsByLayout

- Kind: method
- Signature: (self, layoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsManager", 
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

### frameworks.wulf.windows_system.windows_manager.WindowsManager.getWindow

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsManager", 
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

### frameworks.wulf.windows_system.windows_manager.WindowsManager.getWindowsArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsManager", 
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

### frameworks.wulf.windows_system.windows_manager.WindowsManager.loadView

- Kind: method
- Signature: (self, layoutID, viewClass, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsManager", 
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

### frameworks.wulf.windows_system.windows_manager.WindowsManager.removeWindowsArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_manager.WindowsManager", 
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

### frameworks.wulf.windows_system.windows_manager._logger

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
      "type": "logging.RootLogger"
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

- frameworks.wulf.windows_system.windows_manager.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.PyObjectEntity._unbind (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.PyObjectEntity — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_manager.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_manager.PyObjectEntity — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.windows_system.windows_manager.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsArea.addWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsArea.cascade (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsArea.center (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsArea.getFirstWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsArea.getLastWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsArea.getNextNeighbor (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsArea.getPreviousNeighbor (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsArea.move (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsArea.removeWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsArea — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_manager.WindowsArea.areaID (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_manager.WindowsArea — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsManager._cViewStatusChangedEvent (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsManager._cWindowShowingStatusChangedEvent (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsManager._cWindowStatusChangedEvent (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsManager.addWindowsArea (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsManager.create (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsManager.destroy (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsManager.findViews (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsManager.findWindows (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsManager.getMainWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsManager.getView (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsManager.getViewByLayoutID (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsManager.getViewsByLayout (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsManager.getWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsManager.getWindowsArea (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsManager.loadView (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — DECLARES_METHOD → frameworks.wulf.windows_system.windows_manager.WindowsManager.removeWindowsArea (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_manager.WindowsManager — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.windows_system.windows_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- frameworks.wulf.windows_system.windows_manager — IMPORTS → Event (Runtime module namespace reference)
- frameworks.wulf.windows_system.windows_manager — IMPORTS → logging (Runtime module namespace reference)
- frameworks.wulf.windows_system.windows_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:56Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 39 relationships.
