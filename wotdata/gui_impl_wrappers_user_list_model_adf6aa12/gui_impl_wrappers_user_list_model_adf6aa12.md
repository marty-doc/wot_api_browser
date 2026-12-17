# gui.impl.wrappers.user_list_model runtime API

- Module: gui.impl.wrappers.user_list_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:18Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### gui.impl.wrappers.user_list_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Event", 
    "ListModel", 
    "T", 
    "UserListModel", 
    "WeakMethodProxy", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing"
  ]
}

### gui.impl.wrappers.user_list_model.ListModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "_initialize", 
    "getItems", 
    "getItemsType", 
    "getSelectedIndices", 
    "getSelectedIndicesType", 
    "onItemClicked", 
    "onSelectionChanged", 
    "setItems", 
    "setSelectedIndices"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel", 
    "typing.Generic"
  ]
}

### gui.impl.wrappers.user_list_model.ListModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.ListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/list_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.ListModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.ListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/list_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.ListModel.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.ListModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/list_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.ListModel.getSelectedIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.ListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/list_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.ListModel.getSelectedIndicesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.ListModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/list_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.ListModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.ListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/list_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.ListModel.setSelectedIndices

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.ListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/list_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_UserListModel__onItemClicked", 
    "_UserListModel__onSelectionChanged", 
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "_initialize", 
    "addArray", 
    "addBool", 
    "addNumber", 
    "addReal", 
    "addSelectedIndex", 
    "addString", 
    "addViewModel", 
    "clearItems", 
    "findIndexes", 
    "findItems", 
    "getItem", 
    "getItemsLength", 
    "getSelectedItem", 
    "getSelectedItems", 
    "invalidate", 
    "onUserItemClicked", 
    "onUserSelectionChanged", 
    "removeItemByIndex", 
    "removeItemByIndexes", 
    "removeSelectedIndexes", 
    "reserve"
  ], 
  "bases": [
    "gui.impl.gen.view_models.ui_kit.list_model.ListModel"
  ]
}

### gui.impl.wrappers.user_list_model.UserListModel._UserListModel__onItemClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel._UserListModel__onSelectionChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.addArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.addBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.addNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.addReal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.addSelectedIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.addString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.addViewModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.clearItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.findIndexes

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.findItems

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.getItem

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.getItemsLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.getSelectedItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.getSelectedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.removeItemByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.removeItemByIndexes

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.removeSelectedIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.UserListModel.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.wrappers.user_list_model.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capacity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.wrappers.user_list_model.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.wrappers.user_list_model._logger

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

- gui.impl.wrappers.user_list_model.ListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.ListModel._initialize (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.ListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.ListModel.getItems (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.ListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.ListModel.getItemsType (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.ListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.ListModel.getSelectedIndices (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.ListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.ListModel.getSelectedIndicesType (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.ListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.ListModel.setItems (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.ListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.ListModel.setSelectedIndices (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.ListModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.wrappers.user_list_model.ListModel — INHERITS → typing.Generic (Runtime class __bases__)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel._UserListModel__onItemClicked (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel._UserListModel__onSelectionChanged (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel._initialize (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.addArray (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.addBool (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.addNumber (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.addReal (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.addSelectedIndex (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.addString (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.addViewModel (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.clearItems (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.findIndexes (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.findItems (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.getItem (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.getItemsLength (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.getSelectedItem (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.getSelectedItems (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.invalidate (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.removeItemByIndex (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.removeItemByIndexes (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.removeSelectedIndexes (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — DECLARES_METHOD → gui.impl.wrappers.user_list_model.UserListModel.reserve (Runtime class dictionary)
- gui.impl.wrappers.user_list_model.UserListModel — INHERITS → gui.impl.gen.view_models.ui_kit.list_model.ListModel (Runtime class __bases__)
- gui.impl.wrappers.user_list_model.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.wrappers.user_list_model — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.wrappers.user_list_model — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.wrappers.user_list_model — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.wrappers.user_list_model — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:18Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 37 relationships.
