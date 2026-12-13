# persistent_data_cache_common.manager runtime API

- Module: persistent_data_cache_common.manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:14Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### persistent_data_cache_common.manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "DEFAULT_SAVING_TIMEOUT", 
    "DefaultPDCManager", 
    "ForceCreatingPDCManager", 
    "MeasureExecutionTime", 
    "OrderedDict", 
    "PDProvider", 
    "SoftException", 
    "absolute_import", 
    "getLogger", 
    "itervalues", 
    "typing", 
    "wg_async"
  ]
}

### persistent_data_cache_common.manager.DEFAULT_SAVING_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### persistent_data_cache_common.manager.DefaultPDCManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_cache", 
    "_dataCreateTiming", 
    "_dataProviders", 
    "_loadData", 
    "_logger", 
    "_register", 
    "_start", 
    "_started", 
    "fini", 
    "load", 
    "save", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.manager.DefaultPDCManager._loadData

- Kind: method
- Signature: (self, dataProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.DefaultPDCManager"
}

### persistent_data_cache_common.manager.DefaultPDCManager._register

- Kind: method
- Signature: (self, name, factory, serializer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.DefaultPDCManager"
}

### persistent_data_cache_common.manager.DefaultPDCManager._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.DefaultPDCManager"
}

### persistent_data_cache_common.manager.DefaultPDCManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.DefaultPDCManager"
}

### persistent_data_cache_common.manager.DefaultPDCManager.load

- Kind: method
- Signature: (self, name, factory, serializer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.DefaultPDCManager"
}

### persistent_data_cache_common.manager.DefaultPDCManager.save

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.DefaultPDCManager"
}

### persistent_data_cache_common.manager.DefaultPDCManager.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.DefaultPDCManager"
}

### persistent_data_cache_common.manager.ForceCreatingPDCManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_loadData"
  ], 
  "bases": [
    "persistent_data_cache_common.manager.DefaultPDCManager"
  ]
}

### persistent_data_cache_common.manager.ForceCreatingPDCManager._loadData

- Kind: method
- Signature: (self, dataProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.ForceCreatingPDCManager"
}

### persistent_data_cache_common.manager.MeasureExecutionTime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_createMetricName", 
    "_logger", 
    "_metricName", 
    "_totalTime", 
    "printTotalTime", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.manager.MeasureExecutionTime._createMetricName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.MeasureExecutionTime"
}

### persistent_data_cache_common.manager.MeasureExecutionTime.printTotalTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.MeasureExecutionTime"
}

### persistent_data_cache_common.manager.MeasureExecutionTime.start

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.MeasureExecutionTime"
}

### persistent_data_cache_common.manager.OrderedDict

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

### persistent_data_cache_common.manager.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.PDProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_data", 
    "_factory", 
    "_logger", 
    "_name", 
    "_serializer", 
    "create", 
    "deserialize", 
    "destroy", 
    "get", 
    "getSerializerClass", 
    "isDataCreated", 
    "name", 
    "serialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.manager.PDProvider.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.PDProvider"
}

### persistent_data_cache_common.manager.PDProvider.deserialize

- Kind: method
- Signature: (self, serializedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.PDProvider"
}

### persistent_data_cache_common.manager.PDProvider.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.PDProvider"
}

### persistent_data_cache_common.manager.PDProvider.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.PDProvider"
}

### persistent_data_cache_common.manager.PDProvider.getSerializerClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.PDProvider"
}

### persistent_data_cache_common.manager.PDProvider.isDataCreated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "persistent_data_cache_common.manager.PDProvider"
}

### persistent_data_cache_common.manager.PDProvider.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "persistent_data_cache_common.manager.PDProvider"
}

### persistent_data_cache_common.manager.PDProvider.serialize

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.manager.PDProvider"
}

### persistent_data_cache_common.manager.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### persistent_data_cache_common.manager.getLogger

- Kind: function
- Signature: (*names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache_common.manager.itervalues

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

- persistent_data_cache_common.manager.DefaultPDCManager — DECLARES_METHOD → persistent_data_cache_common.manager.DefaultPDCManager._loadData (Runtime class dictionary)
- persistent_data_cache_common.manager.DefaultPDCManager — DECLARES_METHOD → persistent_data_cache_common.manager.DefaultPDCManager._register (Runtime class dictionary)
- persistent_data_cache_common.manager.DefaultPDCManager — DECLARES_METHOD → persistent_data_cache_common.manager.DefaultPDCManager._start (Runtime class dictionary)
- persistent_data_cache_common.manager.DefaultPDCManager — DECLARES_METHOD → persistent_data_cache_common.manager.DefaultPDCManager.fini (Runtime class dictionary)
- persistent_data_cache_common.manager.DefaultPDCManager — DECLARES_METHOD → persistent_data_cache_common.manager.DefaultPDCManager.load (Runtime class dictionary)
- persistent_data_cache_common.manager.DefaultPDCManager — DECLARES_METHOD → persistent_data_cache_common.manager.DefaultPDCManager.save (Runtime class dictionary)
- persistent_data_cache_common.manager.DefaultPDCManager — DECLARES_METHOD → persistent_data_cache_common.manager.DefaultPDCManager.start (Runtime class dictionary)
- persistent_data_cache_common.manager.DefaultPDCManager — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.manager.ForceCreatingPDCManager — DECLARES_METHOD → persistent_data_cache_common.manager.ForceCreatingPDCManager._loadData (Runtime class dictionary)
- persistent_data_cache_common.manager.ForceCreatingPDCManager — INHERITS → persistent_data_cache_common.manager.DefaultPDCManager (Runtime class __bases__)
- persistent_data_cache_common.manager.MeasureExecutionTime — DECLARES_METHOD → persistent_data_cache_common.manager.MeasureExecutionTime._createMetricName (Runtime class dictionary)
- persistent_data_cache_common.manager.MeasureExecutionTime — DECLARES_METHOD → persistent_data_cache_common.manager.MeasureExecutionTime.printTotalTime (Runtime class dictionary)
- persistent_data_cache_common.manager.MeasureExecutionTime — DECLARES_METHOD → persistent_data_cache_common.manager.MeasureExecutionTime.start (Runtime class dictionary)
- persistent_data_cache_common.manager.MeasureExecutionTime — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.manager.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.manager.OrderedDict.clear (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.manager.OrderedDict.copy (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.manager.OrderedDict.fromkeys (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.manager.OrderedDict.items (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.manager.OrderedDict.iteritems (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.manager.OrderedDict.iterkeys (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.manager.OrderedDict.itervalues (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.manager.OrderedDict.keys (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.manager.OrderedDict.move_to_end (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.manager.OrderedDict.pop (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.manager.OrderedDict.popitem (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.manager.OrderedDict.setdefault (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.manager.OrderedDict.update (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.manager.OrderedDict.values (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- persistent_data_cache_common.manager.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- persistent_data_cache_common.manager.PDProvider — DECLARES_METHOD → persistent_data_cache_common.manager.PDProvider.create (Runtime class dictionary)
- persistent_data_cache_common.manager.PDProvider — DECLARES_METHOD → persistent_data_cache_common.manager.PDProvider.deserialize (Runtime class dictionary)
- persistent_data_cache_common.manager.PDProvider — DECLARES_METHOD → persistent_data_cache_common.manager.PDProvider.destroy (Runtime class dictionary)
- persistent_data_cache_common.manager.PDProvider — DECLARES_METHOD → persistent_data_cache_common.manager.PDProvider.get (Runtime class dictionary)
- persistent_data_cache_common.manager.PDProvider — DECLARES_METHOD → persistent_data_cache_common.manager.PDProvider.getSerializerClass (Runtime class dictionary)
- persistent_data_cache_common.manager.PDProvider — DECLARES_METHOD → persistent_data_cache_common.manager.PDProvider.serialize (Runtime class dictionary)
- persistent_data_cache_common.manager.PDProvider — DECLARES_PROPERTY → persistent_data_cache_common.manager.PDProvider.isDataCreated (Runtime property descriptor)
- persistent_data_cache_common.manager.PDProvider — DECLARES_PROPERTY → persistent_data_cache_common.manager.PDProvider.name (Runtime property descriptor)
- persistent_data_cache_common.manager.PDProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.manager.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- persistent_data_cache_common.manager — IMPORTS → typing (Runtime module namespace reference)
- persistent_data_cache_common.manager — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:14Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 42 relationships.
