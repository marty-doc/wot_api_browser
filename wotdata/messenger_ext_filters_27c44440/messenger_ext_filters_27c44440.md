# messenger.ext.filters runtime API

- Module: messenger.ext.filters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:58Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### messenger.ext.filters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "MessageFiltersChain", 
    "MessengerStorageDescriptor", 
    "PlayerCtxStorage", 
    "absolute_import", 
    "chain", 
    "collection", 
    "g_settings"
  ]
}

### messenger.ext.filters.GUI_SETTINGS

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

### messenger.ext.filters.MessageFiltersChain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_MessageFiltersChain__ms_onUserPreferencesUpdated", 
    "_MessageFiltersChain__pc_onAccountAttrsChanged", 
    "fini", 
    "init", 
    "playerCtx"
  ], 
  "bases": [
    "messenger.ext.filters.chain.FiltersChain"
  ]
}

### messenger.ext.filters.MessageFiltersChain._MessageFiltersChain__ms_onUserPreferencesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.MessageFiltersChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/__init__.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.MessageFiltersChain._MessageFiltersChain__pc_onAccountAttrsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.MessageFiltersChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/__init__.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.MessageFiltersChain.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.MessageFiltersChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.MessageFiltersChain.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.MessageFiltersChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/__init__.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### messenger.ext.filters.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.MessengerStorageDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_PlayerCtxStorage__accAttrs", 
    "_PlayerCtxStorage__banInfo", 
    "_PlayerCtxStorage__cachedItems", 
    "_PlayerCtxStorage__clanInfo", 
    "_PlayerCtxStorage__denunciations", 
    "_PlayerCtxStorage__eManager", 
    "_getCachedData", 
    "_setCachedData", 
    "addDenunciationFor", 
    "clear", 
    "getBanInfo", 
    "getCachedItem", 
    "getClanAbbrev", 
    "getClanDbID", 
    "getClanInfo", 
    "getClanRole", 
    "hasAnyDenunciationSubmitted", 
    "hasDenunciationFor", 
    "isBanned", 
    "isChatAdmin", 
    "isGameAdmin", 
    "onAccountAttrsChanged", 
    "onClanInfoChanged", 
    "onDenunciationsChanged", 
    "setAccountAttrs", 
    "setBanInfo", 
    "setCachedItem", 
    "setClanInfo"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### messenger.ext.filters.PlayerCtxStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.addDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "violatorID", 
      "topicID", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.getCachedItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Kind: method
- Signature: (self, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "violatorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.hasDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "violatorID", 
      "topicID", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.isBanned

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.isChatAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.isGameAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.setAccountAttrs

- Kind: method
- Signature: (self, accAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accAttrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.setBanInfo

- Kind: method
- Signature: (self, banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "banInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.setCachedItem

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.PlayerCtxStorage.setClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 71, 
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

- messenger.ext.filters.MessageFiltersChain — DECLARES_METHOD → messenger.ext.filters.MessageFiltersChain._MessageFiltersChain__ms_onUserPreferencesUpdated (Runtime class dictionary)
- messenger.ext.filters.MessageFiltersChain — DECLARES_METHOD → messenger.ext.filters.MessageFiltersChain._MessageFiltersChain__pc_onAccountAttrsChanged (Runtime class dictionary)
- messenger.ext.filters.MessageFiltersChain — DECLARES_METHOD → messenger.ext.filters.MessageFiltersChain.fini (Runtime class dictionary)
- messenger.ext.filters.MessageFiltersChain — DECLARES_METHOD → messenger.ext.filters.MessageFiltersChain.init (Runtime class dictionary)
- messenger.ext.filters.MessageFiltersChain — INHERITS → messenger.ext.filters.chain.FiltersChain (Runtime class __bases__)
- messenger.ext.filters.MessengerStorageDescriptor — DECLARES_METHOD → messenger.ext.filters.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.ext.filters.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.filters.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.ext.filters — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- messenger.ext.filters — IMPORTS → messenger.ext.filters.chain (Runtime module namespace reference)
- messenger.ext.filters — IMPORTS → messenger.ext.filters.collection (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:58Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 30 relationships.
