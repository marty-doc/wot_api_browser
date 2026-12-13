# shared_utils.account_helpers.BattleResultsCache runtime API

- Module: shared_utils.account_helpers.BattleResultsCache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:54Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### shared_utils.account_helpers.BattleResultsCache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountCommands", 
    "BATTLE_RESULTS_VERSION", 
    "BattleResultsCache", 
    "BigWorld", 
    "CACHE_DIR", 
    "LOG_CURRENT_EXCEPTION", 
    "VehicleInteractionDetails", 
    "absolute_import", 
    "base64compat", 
    "clean", 
    "constants", 
    "convertToFullForm", 
    "getFolderName", 
    "load", 
    "os", 
    "partial", 
    "pickle", 
    "save", 
    "unicode_from_utf8", 
    "unpackClientBattleResults", 
    "viewitems", 
    "zlib"
  ]
}

### shared_utils.account_helpers.BattleResultsCache.BATTLE_RESULTS_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleResultsCache__checkErrorsAndGetFromCache", 
    "_BattleResultsCache__onGetResponse", 
    "_BattleResultsCache__onStreamComplete", 
    "get", 
    "getOther", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache._BattleResultsCache__checkErrorsAndGetFromCache

- Kind: method
- Signature: (self, arenaUniqueID, uniqueFolderName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
}

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache._BattleResultsCache__onGetResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
}

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache._BattleResultsCache__onStreamComplete

- Kind: method
- Signature: (self, callback, resultsSubUrl, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
}

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.get

- Kind: method
- Signature: (self, arenaUniqueID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
}

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.getOther

- Kind: method
- Signature: (self, arenaUniqueID, resultsSubUrl, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
}

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
}

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
}

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
}

### shared_utils.account_helpers.BattleResultsCache.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fromPacked", 
    "pack", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails.fromPacked

- Kind: method
- Signature: (packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails"
}

### shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails"
}

### shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails"
}

### shared_utils.account_helpers.BattleResultsCache.clean

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.account_helpers.BattleResultsCache.convertToFullForm

- Kind: function
- Signature: (compactForm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.account_helpers.BattleResultsCache.getFolderName

- Kind: function
- Signature: (uniqueFolderName, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.account_helpers.BattleResultsCache.load

- Kind: function
- Signature: (uniqueFolderName, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.account_helpers.BattleResultsCache.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.account_helpers.BattleResultsCache.save

- Kind: function
- Signature: (accountName, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.account_helpers.BattleResultsCache.unicode_from_utf8

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.account_helpers.BattleResultsCache.unpackClientBattleResults

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.account_helpers.BattleResultsCache.viewitems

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

- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache — DECLARES_METHOD → shared_utils.account_helpers.BattleResultsCache.BattleResultsCache._BattleResultsCache__checkErrorsAndGetFromCache (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache — DECLARES_METHOD → shared_utils.account_helpers.BattleResultsCache.BattleResultsCache._BattleResultsCache__onGetResponse (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache — DECLARES_METHOD → shared_utils.account_helpers.BattleResultsCache.BattleResultsCache._BattleResultsCache__onStreamComplete (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache — DECLARES_METHOD → shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.get (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache — DECLARES_METHOD → shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.getOther (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache — DECLARES_METHOD → shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.onAccountBecomeNonPlayer (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache — DECLARES_METHOD → shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.onAccountBecomePlayer (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache — DECLARES_METHOD → shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.setAccount (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails — DECLARES_METHOD → shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails.fromPacked (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails — DECLARES_METHOD → shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails.pack (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails — DECLARES_METHOD → shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails.toDict (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.account_helpers.BattleResultsCache.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.account_helpers.BattleResultsCache — IMPORTS → AccountCommands (Runtime module namespace reference)
- shared_utils.account_helpers.BattleResultsCache — IMPORTS → BigWorld (Runtime module namespace reference)
- shared_utils.account_helpers.BattleResultsCache — IMPORTS → constants (Runtime module namespace reference)
- shared_utils.account_helpers.BattleResultsCache — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- shared_utils.account_helpers.BattleResultsCache — IMPORTS → os (Runtime module namespace reference)
- shared_utils.account_helpers.BattleResultsCache — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)
- shared_utils.account_helpers.BattleResultsCache — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:54Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 21 relationships.
