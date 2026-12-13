# messenger.storage.shown_messages_storage runtime API

- Module: messenger.storage.shown_messages_storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:37Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### messenger.storage.shown_messages_storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ShownMessagesStorage", 
    "SimpleCachedStorage", 
    "absolute_import", 
    "listitems"
  ]
}

### messenger.storage.shown_messages_storage.ShownMessagesStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ShownMessagesStorage__channelShownMessageIDs", 
    "_getCachedData", 
    "_setCachedData", 
    "clear", 
    "getMessages", 
    "setMessages"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### messenger.storage.shown_messages_storage.ShownMessagesStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.ShownMessagesStorage"
}

### messenger.storage.shown_messages_storage.ShownMessagesStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.ShownMessagesStorage"
}

### messenger.storage.shown_messages_storage.ShownMessagesStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.ShownMessagesStorage"
}

### messenger.storage.shown_messages_storage.ShownMessagesStorage.getMessages

- Kind: method
- Signature: (self, channelID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.ShownMessagesStorage"
}

### messenger.storage.shown_messages_storage.ShownMessagesStorage.setMessages

- Kind: method
- Signature: (self, channelID, messageIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.ShownMessagesStorage"
}

### messenger.storage.shown_messages_storage.SimpleCachedStorage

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

### messenger.storage.shown_messages_storage.SimpleCachedStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage"
}

### messenger.storage.shown_messages_storage.SimpleCachedStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage"
}

### messenger.storage.shown_messages_storage.SimpleCachedStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage"
}

### messenger.storage.shown_messages_storage.SimpleCachedStorage.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage"
}

### messenger.storage.shown_messages_storage.SimpleCachedStorage.makeRecordInCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage"
}

### messenger.storage.shown_messages_storage.SimpleCachedStorage.restoreFromCache

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage"
}

### messenger.storage.shown_messages_storage.SimpleCachedStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage"
}

### messenger.storage.shown_messages_storage.listitems

- Kind: function
- Signature: (d)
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

- messenger.storage.shown_messages_storage.ShownMessagesStorage — DECLARES_METHOD → messenger.storage.shown_messages_storage.ShownMessagesStorage._getCachedData (Runtime class dictionary)
- messenger.storage.shown_messages_storage.ShownMessagesStorage — DECLARES_METHOD → messenger.storage.shown_messages_storage.ShownMessagesStorage._setCachedData (Runtime class dictionary)
- messenger.storage.shown_messages_storage.ShownMessagesStorage — DECLARES_METHOD → messenger.storage.shown_messages_storage.ShownMessagesStorage.clear (Runtime class dictionary)
- messenger.storage.shown_messages_storage.ShownMessagesStorage — DECLARES_METHOD → messenger.storage.shown_messages_storage.ShownMessagesStorage.getMessages (Runtime class dictionary)
- messenger.storage.shown_messages_storage.ShownMessagesStorage — DECLARES_METHOD → messenger.storage.shown_messages_storage.ShownMessagesStorage.setMessages (Runtime class dictionary)
- messenger.storage.shown_messages_storage.ShownMessagesStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.shown_messages_storage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.shown_messages_storage.SimpleCachedStorage._getCachedData (Runtime class dictionary)
- messenger.storage.shown_messages_storage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.shown_messages_storage.SimpleCachedStorage._setCachedData (Runtime class dictionary)
- messenger.storage.shown_messages_storage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.shown_messages_storage.SimpleCachedStorage.clear (Runtime class dictionary)
- messenger.storage.shown_messages_storage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.shown_messages_storage.SimpleCachedStorage.init (Runtime class dictionary)
- messenger.storage.shown_messages_storage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.shown_messages_storage.SimpleCachedStorage.makeRecordInCache (Runtime class dictionary)
- messenger.storage.shown_messages_storage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.shown_messages_storage.SimpleCachedStorage.restoreFromCache (Runtime class dictionary)
- messenger.storage.shown_messages_storage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.shown_messages_storage.SimpleCachedStorage.switch (Runtime class dictionary)
- messenger.storage.shown_messages_storage.SimpleCachedStorage — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:37Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 14 relationships.
