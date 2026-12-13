# gui.shared.items_parameters.base_params runtime API

- Module: gui.shared.items_parameters.base_params
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:23Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.shared.items_parameters.base_params

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CompatibleParams", 
    "GUI_SETTINGS", 
    "ParameterBase", 
    "ParamsDictProxy", 
    "WeightedParam", 
    "absolute_import", 
    "defaultdict", 
    "formatCompatibles", 
    "g_paramsCache", 
    "getInstalledModuleVehicle", 
    "inspect", 
    "iteritems", 
    "itervalues"
  ]
}

### gui.shared.items_parameters.base_params.CompatibleParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getCompatible", 
    "compatibles"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.ParameterBase"
  ]
}

### gui.shared.items_parameters.base_params.CompatibleParams._getCompatible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.base_params.CompatibleParams"
}

### gui.shared.items_parameters.base_params.CompatibleParams.compatibles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.base_params.CompatibleParams"
}

### gui.shared.items_parameters.base_params.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.shared.items_parameters.base_params.ParameterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_extractRawParams", 
    "_getCompatible", 
    "_getPrecachedInfo", 
    "_getRawParams", 
    "getAllDataDict", 
    "getParamsDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.base_params.ParameterBase._extractRawParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.base_params.ParameterBase"
}

### gui.shared.items_parameters.base_params.ParameterBase._getCompatible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.base_params.ParameterBase"
}

### gui.shared.items_parameters.base_params.ParameterBase._getPrecachedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.base_params.ParameterBase"
}

### gui.shared.items_parameters.base_params.ParameterBase._getRawParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.base_params.ParameterBase"
}

### gui.shared.items_parameters.base_params.ParameterBase.getAllDataDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.base_params.ParameterBase"
}

### gui.shared.items_parameters.base_params.ParameterBase.getParamsDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.base_params.ParameterBase"
}

### gui.shared.items_parameters.base_params.ParamsDictProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_ParamsDictProxy__allAreLoaded", 
    "_ParamsDictProxy__cachedParams", 
    "_ParamsDictProxy__checkConditions", 
    "_ParamsDictProxy__conditions", 
    "_ParamsDictProxy__filteredByConditions", 
    "_ParamsDictProxy__loadAllValues", 
    "_ParamsDictProxy__paramsCalculator", 
    "_ParamsDictProxy__popped", 
    "get", 
    "items", 
    "iteritems", 
    "keys", 
    "pop", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.base_params.ParamsDictProxy._ParamsDictProxy__checkConditions

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.base_params.ParamsDictProxy"
}

### gui.shared.items_parameters.base_params.ParamsDictProxy._ParamsDictProxy__loadAllValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.base_params.ParamsDictProxy"
}

### gui.shared.items_parameters.base_params.ParamsDictProxy.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.base_params.ParamsDictProxy"
}

### gui.shared.items_parameters.base_params.ParamsDictProxy.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.base_params.ParamsDictProxy"
}

### gui.shared.items_parameters.base_params.ParamsDictProxy.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.base_params.ParamsDictProxy"
}

### gui.shared.items_parameters.base_params.ParamsDictProxy.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.base_params.ParamsDictProxy"
}

### gui.shared.items_parameters.base_params.ParamsDictProxy.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.base_params.ParamsDictProxy"
}

### gui.shared.items_parameters.base_params.ParamsDictProxy.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.base_params.ParamsDictProxy"
}

### gui.shared.items_parameters.base_params.WeightedParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "weight"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.CompatibleParams"
  ]
}

### gui.shared.items_parameters.base_params.WeightedParam.weight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.base_params.WeightedParam"
}

### gui.shared.items_parameters.base_params.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.shared.items_parameters.base_params.formatCompatibles

- Kind: function
- Signature: (name, collection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.base_params.getInstalledModuleVehicle

- Kind: function
- Signature: (vehicleDescr, itemDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.base_params.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.base_params.itervalues

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.shared.items_parameters.base_params.CompatibleParams — DECLARES_METHOD → gui.shared.items_parameters.base_params.CompatibleParams._getCompatible (Runtime class dictionary)
- gui.shared.items_parameters.base_params.CompatibleParams — DECLARES_PROPERTY → gui.shared.items_parameters.base_params.CompatibleParams.compatibles (Runtime property descriptor)
- gui.shared.items_parameters.base_params.CompatibleParams — INHERITS → gui.shared.items_parameters.base_params.ParameterBase (Runtime class __bases__)
- gui.shared.items_parameters.base_params.ParameterBase — DECLARES_METHOD → gui.shared.items_parameters.base_params.ParameterBase._extractRawParams (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParameterBase — DECLARES_METHOD → gui.shared.items_parameters.base_params.ParameterBase._getCompatible (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParameterBase — DECLARES_METHOD → gui.shared.items_parameters.base_params.ParameterBase._getPrecachedInfo (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParameterBase — DECLARES_METHOD → gui.shared.items_parameters.base_params.ParameterBase._getRawParams (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParameterBase — DECLARES_METHOD → gui.shared.items_parameters.base_params.ParameterBase.getAllDataDict (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParameterBase — DECLARES_METHOD → gui.shared.items_parameters.base_params.ParameterBase.getParamsDict (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParameterBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.base_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.base_params.ParamsDictProxy._ParamsDictProxy__checkConditions (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.base_params.ParamsDictProxy._ParamsDictProxy__loadAllValues (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.base_params.ParamsDictProxy.get (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.base_params.ParamsDictProxy.items (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.base_params.ParamsDictProxy.iteritems (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.base_params.ParamsDictProxy.keys (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.base_params.ParamsDictProxy.pop (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.base_params.ParamsDictProxy.values (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParamsDictProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.base_params.WeightedParam — DECLARES_PROPERTY → gui.shared.items_parameters.base_params.WeightedParam.weight (Runtime property descriptor)
- gui.shared.items_parameters.base_params.WeightedParam — INHERITS → gui.shared.items_parameters.base_params.CompatibleParams (Runtime class __bases__)
- gui.shared.items_parameters.base_params.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.items_parameters.base_params — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.shared.items_parameters.base_params — IMPORTS → inspect (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:23Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 24 relationships.
