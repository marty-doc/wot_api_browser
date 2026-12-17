# messenger.storage.shown_messages_storage runtime API

- Module: messenger.storage.shown_messages_storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:01Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### messenger.storage.shown_messages_storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 6, 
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
  "owner_class": "messenger.storage.shown_messages_storage.ShownMessagesStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/shown_messages_storage.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.storage.shown_messages_storage.ShownMessagesStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.ShownMessagesStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/shown_messages_storage.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.storage.shown_messages_storage.ShownMessagesStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.ShownMessagesStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/shown_messages_storage.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.storage.shown_messages_storage.ShownMessagesStorage.getMessages

- Kind: method
- Signature: (self, channelID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.ShownMessagesStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/shown_messages_storage.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.storage.shown_messages_storage.ShownMessagesStorage.setMessages

- Kind: method
- Signature: (self, channelID, messageIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.ShownMessagesStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channelID", 
      "messageIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/shown_messages_storage.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.storage.shown_messages_storage.SimpleCachedStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/local_cache.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.storage.shown_messages_storage.SimpleCachedStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/local_cache.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.storage.shown_messages_storage.SimpleCachedStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/local_cache.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.storage.shown_messages_storage.SimpleCachedStorage.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/local_cache.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.storage.shown_messages_storage.SimpleCachedStorage.makeRecordInCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/local_cache.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.storage.shown_messages_storage.SimpleCachedStorage.restoreFromCache

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/local_cache.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.storage.shown_messages_storage.SimpleCachedStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.shown_messages_storage.SimpleCachedStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/local_cache.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.storage.shown_messages_storage.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 721, 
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

- 2026-12-17T13:08:01Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 14 relationships.
