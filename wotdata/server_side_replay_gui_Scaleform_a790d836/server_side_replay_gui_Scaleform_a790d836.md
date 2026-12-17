# server_side_replay.gui.Scaleform runtime API

- Module: server_side_replay.gui.Scaleform
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:13Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### server_side_replay.gui.Scaleform

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IItemsCache", 
    "absolute_import", 
    "dependency", 
    "isSsrPlayEnabled", 
    "registerMainMenuEntries", 
    "registerMenuItems", 
    "showReplays"
  ]
}

### server_side_replay.gui.Scaleform.IItemsCache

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

### server_side_replay.gui.Scaleform.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.Scaleform.IItemsCache"
}

### server_side_replay.gui.Scaleform.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "server_side_replay.gui.Scaleform.IItemsCache", 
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

### server_side_replay.gui.Scaleform.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "server_side_replay.gui.Scaleform.IItemsCache", 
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

### server_side_replay.gui.Scaleform.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.Scaleform.IItemsCache"
}

### server_side_replay.gui.Scaleform.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "server_side_replay.gui.Scaleform.IItemsCache", 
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

### server_side_replay.gui.Scaleform.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "server_side_replay.gui.Scaleform.IItemsCache", 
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

### server_side_replay.gui.Scaleform.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.Scaleform.IItemsCache"
}

### server_side_replay.gui.Scaleform.isSsrPlayEnabled

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### server_side_replay.gui.Scaleform.registerMainMenuEntries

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
    "filename": "server_side_replay/scripts/client/server_side_replay/gui/Scaleform/__init__.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### server_side_replay.gui.Scaleform.registerMenuItems

- Kind: function
- Signature: (hangarMode, menuItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "hangarMode", 
      "menuItems"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### server_side_replay.gui.Scaleform.showReplays

- Kind: function
- Signature: (location=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "location"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "server_side_replay/scripts/client/server_side_replay/gui/shared/event_dispatcher.py", 
    "first_line": 12, 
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

- server_side_replay.gui.Scaleform.IItemsCache — DECLARES_METHOD → server_side_replay.gui.Scaleform.IItemsCache.fini (Runtime class dictionary)
- server_side_replay.gui.Scaleform.IItemsCache — DECLARES_METHOD → server_side_replay.gui.Scaleform.IItemsCache.init (Runtime class dictionary)
- server_side_replay.gui.Scaleform.IItemsCache — DECLARES_METHOD → server_side_replay.gui.Scaleform.IItemsCache.onDisconnected (Runtime class dictionary)
- server_side_replay.gui.Scaleform.IItemsCache — DECLARES_METHOD → server_side_replay.gui.Scaleform.IItemsCache.update (Runtime class dictionary)
- server_side_replay.gui.Scaleform.IItemsCache — DECLARES_PROPERTY → server_side_replay.gui.Scaleform.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- server_side_replay.gui.Scaleform.IItemsCache — DECLARES_PROPERTY → server_side_replay.gui.Scaleform.IItemsCache.items (Runtime property descriptor)
- server_side_replay.gui.Scaleform.IItemsCache — DECLARES_PROPERTY → server_side_replay.gui.Scaleform.IItemsCache.waitForSync (Runtime property descriptor)
- server_side_replay.gui.Scaleform.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- server_side_replay.gui.Scaleform — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:13Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 9 relationships.
