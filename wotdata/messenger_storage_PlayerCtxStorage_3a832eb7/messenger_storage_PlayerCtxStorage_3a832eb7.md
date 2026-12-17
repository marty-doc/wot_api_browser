# messenger.storage.PlayerCtxStorage runtime API

- Module: messenger.storage.PlayerCtxStorage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:00Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### messenger.storage.PlayerCtxStorage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCOUNT_ATTR", 
    "Event", 
    "LOG_WARNING", 
    "PlayerCtxStorage", 
    "SimpleCachedStorage", 
    "WG_GAMES", 
    "absolute_import", 
    "basestring"
  ]
}

### messenger.storage.PlayerCtxStorage.ACCOUNT_ATTR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ADMIN", 
    "ALPHA", 
    "AOGAS", 
    "ARENA_CHANGE", 
    "BATTLE_TYPE_CHANGE", 
    "CBETA", 
    "CHAT_ADMIN", 
    "CLAN", 
    "DAILY_BONUS_1", 
    "DAILY_BONUS_2", 
    "DAILY_MULTIPLIED_XP", 
    "EXCLUDED_FROM_FAIRPLAY", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "MERCENARY", 
    "NEWBIE_FEATURES_DISABLED", 
    "OBETA", 
    "OUT_OF_SESSION_WALLET", 
    "PAYMENTS", 
    "PREMIUM", 
    "RANDOM_BATTLES", 
    "RATING", 
    "ROAMING", 
    "STATISTICS", 
    "SUSPENDED", 
    "USER_INFO"
  ], 
  "bases": []
}

### messenger.storage.PlayerCtxStorage.LOG_WARNING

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
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage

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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.addDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getCachedItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Kind: method
- Signature: (self, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.hasDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.isBanned

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.isChatAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.isGameAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setAccountAttrs

- Kind: method
- Signature: (self, accAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setBanInfo

- Kind: method
- Signature: (self, banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setCachedItem

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage", 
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

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage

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

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage", 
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

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage", 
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

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage", 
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

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage", 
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

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage.makeRecordInCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage", 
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

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage.restoreFromCache

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage", 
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

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage", 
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

### messenger.storage.PlayerCtxStorage.WG_GAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BLITZ", 
    "GENERALS", 
    "MOB", 
    "TANKS", 
    "WARPLANES", 
    "WARSHIPS", 
    "WEB"
  ], 
  "bases": []
}

### messenger.storage.PlayerCtxStorage.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.PlayerCtxStorage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.SimpleCachedStorage._getCachedData (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.SimpleCachedStorage._setCachedData (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.SimpleCachedStorage.clear (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.SimpleCachedStorage.init (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.SimpleCachedStorage.makeRecordInCache (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.SimpleCachedStorage.restoreFromCache (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.SimpleCachedStorage.switch (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.SimpleCachedStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.storage.PlayerCtxStorage.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.storage.PlayerCtxStorage — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:00Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 30 relationships.
