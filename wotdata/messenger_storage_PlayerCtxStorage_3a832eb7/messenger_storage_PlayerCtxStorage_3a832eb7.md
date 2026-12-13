# messenger.storage.PlayerCtxStorage runtime API

- Module: messenger.storage.PlayerCtxStorage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:37Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### messenger.storage.PlayerCtxStorage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 28, 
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
  "callable": true
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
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
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.addDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getCachedItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Kind: method
- Signature: (self, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.hasDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.isBanned

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.isChatAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.isGameAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setAccountAttrs

- Kind: method
- Signature: (self, accAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setBanInfo

- Kind: method
- Signature: (self, banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setCachedItem

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage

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

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage"
}

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage"
}

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage"
}

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage"
}

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage.makeRecordInCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage"
}

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage.restoreFromCache

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage"
}

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage"
}

### messenger.storage.PlayerCtxStorage.WG_GAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 2, 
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

- 2026-12-13T12:34:37Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 30 relationships.
