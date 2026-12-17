# gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver runtime API

- Module: gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:33:10Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Event", 
    "IItemsCache", 
    "LOG_ERROR", 
    "MIN_INTERVAL_BETWEEN_INVOKES", 
    "QueuedVehicleDossierReceiver", 
    "absolute_import", 
    "adisp_process", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.Event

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

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.Event", 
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

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.LOG_ERROR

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

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.MIN_INTERVAL_BETWEEN_INVOKES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.QueuedVehicleDossierReceiver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_QueuedVehicleDossierReceiver__requestData", 
    "dispose", 
    "invoke", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.QueuedVehicleDossierReceiver._QueuedVehicleDossierReceiver__requestData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.QueuedVehicleDossierReceiver", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.QueuedVehicleDossierReceiver.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.QueuedVehicleDossierReceiver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/QueuedVehicleDossierReceiver.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.QueuedVehicleDossierReceiver.invoke

- Kind: method
- Signature: (self, databaseID, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.QueuedVehicleDossierReceiver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/QueuedVehicleDossierReceiver.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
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

- gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.Event — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.Event.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.QueuedVehicleDossierReceiver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.QueuedVehicleDossierReceiver._QueuedVehicleDossierReceiver__requestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.QueuedVehicleDossierReceiver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.QueuedVehicleDossierReceiver.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.QueuedVehicleDossierReceiver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.QueuedVehicleDossierReceiver.invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver.QueuedVehicleDossierReceiver — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.QueuedVehicleDossierReceiver — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:33:10Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 15 relationships.
