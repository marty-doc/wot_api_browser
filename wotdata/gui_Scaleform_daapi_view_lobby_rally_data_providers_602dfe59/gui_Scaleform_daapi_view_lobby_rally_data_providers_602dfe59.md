# gui.Scaleform.daapi.view.lobby.rally.data_providers runtime API

- Module: gui.Scaleform.daapi.view.lobby.rally.data_providers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:33:21Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.rally.data_providers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BaseRallyListDataProvider", 
    "LOG_ERROR", 
    "SortableDAAPIDataProvider", 
    "absolute_import", 
    "abstractmethod"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getItem", 
    "getRally", 
    "getVO", 
    "mapping", 
    "rebuildIndexes", 
    "rebuildList", 
    "requestUpdatedItemsHandler", 
    "selectedRallyIndex", 
    "updateItems", 
    "updateList"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/data_providers.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/data_providers.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/data_providers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.getItem

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/data_providers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.getRally

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/data_providers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.getVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/data_providers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.mapping

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.rebuildIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/data_providers.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.rebuildList

- Kind: method
- Signature: (self, selectedID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "selectedID", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/data_providers.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.requestUpdatedItemsHandler

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/data_providers.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.selectedRallyIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.updateItems

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/data_providers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.updateList

- Kind: method
- Signature: (self, selectedID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "selectedID", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/data_providers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.LOG_ERROR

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

### gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getSelectedIdxHandler", 
    "pyGetSelectedIdx", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "pySortOn", 
    "sortOnHandler", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider.getSelectedIdxHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider.pyRequestItemAt

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider.pyRequestItemRange

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startIndex", 
      "endIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider.pySortOn

- Kind: method
- Signature: (self, fields, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fields", 
      "order"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider.sortOnHandler

- Kind: method
- Signature: (self, fieldName, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fieldName", 
      "options"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider.sortedCollection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.data_providers.abstractmethod

- Kind: function
- Signature: (funcobj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "funcobj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/abc.py", 
    "first_line": 15, 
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

- gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.getItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.getRally (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.rebuildIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.requestUpdatedItemsHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.updateItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.updateList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.mapping (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider.selectedRallyIndex (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.data_providers.SortableDAAPIDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:33:21Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 23 relationships.
