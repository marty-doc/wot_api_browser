# gui.impl.auxiliary.selected_filters runtime API

- Module: gui.impl.auxiliary.selected_filters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:53Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### gui.impl.auxiliary.selected_filters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseSelectedFilters", 
    "FiltersModel", 
    "OrderedDict", 
    "SubFilterModel", 
    "_FilterData", 
    "absolute_import", 
    "getFilterDecorator", 
    "namedtuple", 
    "operator"
  ]
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BaseSelectedFilters__filters", 
    "_addFilter", 
    "_clearFilters", 
    "_createSubFilterModel", 
    "_delFilter", 
    "_getFilteredItems", 
    "_selectedFilters", 
    "changeFilter", 
    "checkItem", 
    "clear", 
    "getItems", 
    "initFilters", 
    "resetFilters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters._addFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterName", 
      "filterMethod", 
      "op"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters._clearFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters._createSubFilterModel

- Kind: method
- Signature: (filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filterName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters._delFilter

- Kind: method
- Signature: (self, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters._getFilteredItems

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "items"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.changeFilter

- Kind: method
- Signature: (self, filterName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterName", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.checkItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.getItems

- Kind: method
- Signature: (self, items, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "items", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.initFilters

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.resetFilters

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.FiltersModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getFilters", 
    "getFiltersType", 
    "getIsEnabled", 
    "getSelectedFilterCount", 
    "getTotalFilterCount", 
    "onFilterChanged", 
    "onFilterReset", 
    "setFilters", 
    "setIsEnabled", 
    "setSelectedFilterCount", 
    "setTotalFilterCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.auxiliary.selected_filters.FiltersModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/filters_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.FiltersModel.getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/filters_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.FiltersModel.getFiltersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/filters_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.FiltersModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/filters_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.FiltersModel.getSelectedFilterCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/filters_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.FiltersModel.getTotalFilterCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/filters_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.FiltersModel.setFilters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/filters_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.FiltersModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/filters_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.FiltersModel.setSelectedFilterCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/filters_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.FiltersModel.setTotalFilterCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/filters_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.impl.auxiliary.selected_filters.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.auxiliary.selected_filters.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.SubFilterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getIsSelected", 
    "getName", 
    "setIsSelected", 
    "setName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.auxiliary.selected_filters.SubFilterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.SubFilterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/sub_filter_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.SubFilterModel.getIsSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.SubFilterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/sub_filter_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.SubFilterModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.SubFilterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/sub_filter_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.SubFilterModel.setIsSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.SubFilterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/sub_filter_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.SubFilterModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.SubFilterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/sub_filter_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters._FilterData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_FilterData(method, operator)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "method", 
    "operator"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.auxiliary.selected_filters._FilterData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters._FilterData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters._FilterData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _FilterData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters._FilterData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters._FilterData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _FilterData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters._FilterData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.auxiliary.selected_filters._FilterData.method

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.selected_filters._FilterData"
}

### gui.impl.auxiliary.selected_filters._FilterData.operator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.selected_filters._FilterData"
}

### gui.impl.auxiliary.selected_filters.getFilterDecorator

- Kind: function
- Signature: (selectedFitler, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "selectedFitler", 
      "model"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.selected_filters.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.auxiliary.selected_filters.BaseSelectedFilters — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.BaseSelectedFilters._addFilter (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.BaseSelectedFilters._clearFilters (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.BaseSelectedFilters._createSubFilterModel (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.BaseSelectedFilters._delFilter (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.BaseSelectedFilters._getFilteredItems (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.BaseSelectedFilters.changeFilter (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.BaseSelectedFilters.checkItem (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.BaseSelectedFilters.clear (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.BaseSelectedFilters.getItems (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.BaseSelectedFilters.initFilters (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.BaseSelectedFilters.resetFilters (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.selected_filters.FiltersModel — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.FiltersModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.FiltersModel.getFilters (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.FiltersModel.getFiltersType (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.FiltersModel.getIsEnabled (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.FiltersModel.getSelectedFilterCount (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.FiltersModel.getTotalFilterCount (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.FiltersModel.setFilters (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.FiltersModel.setIsEnabled (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.FiltersModel.setSelectedFilterCount (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.FiltersModel.setTotalFilterCount (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.selected_filters.OrderedDict — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.OrderedDict.clear (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.OrderedDict.copy (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.OrderedDict.items (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.OrderedDict.keys (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.OrderedDict.pop (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.OrderedDict.update (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.OrderedDict.values (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.auxiliary.selected_filters.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.auxiliary.selected_filters.SubFilterModel — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.SubFilterModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.SubFilterModel — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.SubFilterModel.getIsSelected (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.SubFilterModel — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.SubFilterModel.getName (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.SubFilterModel — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.SubFilterModel.setIsSelected (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.SubFilterModel — DECLARES_METHOD → gui.impl.auxiliary.selected_filters.SubFilterModel.setName (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.SubFilterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.selected_filters._FilterData — DECLARES_METHOD → gui.impl.auxiliary.selected_filters._FilterData._asdict (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters._FilterData — DECLARES_METHOD → gui.impl.auxiliary.selected_filters._FilterData._make (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters._FilterData — DECLARES_METHOD → gui.impl.auxiliary.selected_filters._FilterData._replace (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters._FilterData — DECLARES_PROPERTY → gui.impl.auxiliary.selected_filters._FilterData.method (Runtime property descriptor)
- gui.impl.auxiliary.selected_filters._FilterData — DECLARES_PROPERTY → gui.impl.auxiliary.selected_filters._FilterData.operator (Runtime property descriptor)
- gui.impl.auxiliary.selected_filters._FilterData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.auxiliary.selected_filters — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:53Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 52 relationships.
