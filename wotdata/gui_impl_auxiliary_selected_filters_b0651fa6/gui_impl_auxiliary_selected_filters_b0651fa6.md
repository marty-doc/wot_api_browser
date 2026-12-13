# gui.impl.auxiliary.selected_filters runtime API

- Module: gui.impl.auxiliary.selected_filters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:28Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### gui.impl.auxiliary.selected_filters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "attribute_count": 17, 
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
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters._clearFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters._createSubFilterModel

- Kind: method
- Signature: (filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters._delFilter

- Kind: method
- Signature: (self, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters._getFilteredItems

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.changeFilter

- Kind: method
- Signature: (self, filterName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.checkItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.getItems

- Kind: method
- Signature: (self, items, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.initFilters

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.resetFilters

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

### gui.impl.auxiliary.selected_filters.FiltersModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

### gui.impl.auxiliary.selected_filters.FiltersModel.getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

### gui.impl.auxiliary.selected_filters.FiltersModel.getFiltersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

### gui.impl.auxiliary.selected_filters.FiltersModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

### gui.impl.auxiliary.selected_filters.FiltersModel.getSelectedFilterCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

### gui.impl.auxiliary.selected_filters.FiltersModel.getTotalFilterCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

### gui.impl.auxiliary.selected_filters.FiltersModel.setFilters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

### gui.impl.auxiliary.selected_filters.FiltersModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

### gui.impl.auxiliary.selected_filters.FiltersModel.setSelectedFilterCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

### gui.impl.auxiliary.selected_filters.FiltersModel.setTotalFilterCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

### gui.impl.auxiliary.selected_filters.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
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
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

### gui.impl.auxiliary.selected_filters.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

### gui.impl.auxiliary.selected_filters.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

### gui.impl.auxiliary.selected_filters.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

### gui.impl.auxiliary.selected_filters.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

### gui.impl.auxiliary.selected_filters.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

### gui.impl.auxiliary.selected_filters.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

### gui.impl.auxiliary.selected_filters.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

### gui.impl.auxiliary.selected_filters.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

### gui.impl.auxiliary.selected_filters.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

### gui.impl.auxiliary.selected_filters.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

### gui.impl.auxiliary.selected_filters.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

### gui.impl.auxiliary.selected_filters.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

### gui.impl.auxiliary.selected_filters.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

### gui.impl.auxiliary.selected_filters.SubFilterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "gui.impl.auxiliary.selected_filters.SubFilterModel"
}

### gui.impl.auxiliary.selected_filters.SubFilterModel.getIsSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.SubFilterModel"
}

### gui.impl.auxiliary.selected_filters.SubFilterModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.SubFilterModel"
}

### gui.impl.auxiliary.selected_filters.SubFilterModel.setIsSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.SubFilterModel"
}

### gui.impl.auxiliary.selected_filters.SubFilterModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters.SubFilterModel"
}

### gui.impl.auxiliary.selected_filters._FilterData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_FilterData(method, operator)

Attributes JSON:
{
  "attribute_count": 14, 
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
  "owner_class": "gui.impl.auxiliary.selected_filters._FilterData"
}

### gui.impl.auxiliary.selected_filters._FilterData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _FilterData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters._FilterData"
}

### gui.impl.auxiliary.selected_filters._FilterData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _FilterData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.selected_filters._FilterData"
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
  "callable": true
}

### gui.impl.auxiliary.selected_filters.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T22:47:28Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 52 relationships.
