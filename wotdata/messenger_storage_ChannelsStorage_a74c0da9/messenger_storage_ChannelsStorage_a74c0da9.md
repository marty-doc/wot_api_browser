# messenger.storage.ChannelsStorage runtime API

- Module: messenger.storage.ChannelsStorage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:36Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### messenger.storage.ChannelsStorage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ChannelsStorage", 
    "LOG_ERROR", 
    "SimpleCachedStorage", 
    "_CHANNELS_MAX_COUNT", 
    "absolute_import", 
    "genClientID4Channel", 
    "lfilter"
  ]
}

### messenger.storage.ChannelsStorage.ChannelsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ChannelsStorage__channels", 
    "_getCachedData", 
    "_setCachedData", 
    "addChannel", 
    "all", 
    "clear", 
    "getChannel", 
    "getChannelByCriteria", 
    "getChannelsByCriteria", 
    "removeChannel"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### messenger.storage.ChannelsStorage.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.storage.ChannelsStorage.SimpleCachedStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_getCachedData", 
    "_setCachedData", 
    "clear", 
    "init", 
    "makeRecordInCache", 
    "onRestoredFromCache", 
    "restoreFromCache", 
    "switch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.storage.ChannelsStorage.SimpleCachedStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage.SimpleCachedStorage"
}

### messenger.storage.ChannelsStorage.SimpleCachedStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage.SimpleCachedStorage"
}

### messenger.storage.ChannelsStorage.SimpleCachedStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage.SimpleCachedStorage"
}

### messenger.storage.ChannelsStorage.SimpleCachedStorage.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage.SimpleCachedStorage"
}

### messenger.storage.ChannelsStorage.SimpleCachedStorage.makeRecordInCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage.SimpleCachedStorage"
}

### messenger.storage.ChannelsStorage.SimpleCachedStorage.restoreFromCache

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage.SimpleCachedStorage"
}

### messenger.storage.ChannelsStorage.SimpleCachedStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage.SimpleCachedStorage"
}

### messenger.storage.ChannelsStorage._CHANNELS_MAX_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.storage.ChannelsStorage.genClientID4Channel

- Kind: function
- Signature: (channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.storage.ChannelsStorage.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.storage.ChannelsStorage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.storage.ChannelsStorage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.storage.ChannelsStorage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.storage.ChannelsStorage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.ChannelsStorage.all (Runtime class dictionary)
- messenger.storage.ChannelsStorage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.ChannelsStorage.clear (Runtime class dictionary)
- messenger.storage.ChannelsStorage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.storage.ChannelsStorage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.storage.ChannelsStorage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.storage.ChannelsStorage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.storage.ChannelsStorage.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.ChannelsStorage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.SimpleCachedStorage._getCachedData (Runtime class dictionary)
- messenger.storage.ChannelsStorage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.SimpleCachedStorage._setCachedData (Runtime class dictionary)
- messenger.storage.ChannelsStorage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.SimpleCachedStorage.clear (Runtime class dictionary)
- messenger.storage.ChannelsStorage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.SimpleCachedStorage.init (Runtime class dictionary)
- messenger.storage.ChannelsStorage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.SimpleCachedStorage.makeRecordInCache (Runtime class dictionary)
- messenger.storage.ChannelsStorage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.SimpleCachedStorage.restoreFromCache (Runtime class dictionary)
- messenger.storage.ChannelsStorage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.SimpleCachedStorage.switch (Runtime class dictionary)
- messenger.storage.ChannelsStorage.SimpleCachedStorage — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:36Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 18 relationships.
