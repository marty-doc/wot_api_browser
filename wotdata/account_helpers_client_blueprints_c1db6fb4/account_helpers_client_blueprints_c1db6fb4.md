# account_helpers.client_blueprints runtime API

- Module: account_helpers.client_blueprints
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:05Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### account_helpers.client_blueprints

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AccountCommands", 
    "ClientBlueprints", 
    "IItemsCache", 
    "_BLUEPRINT_KEY", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getFragmentNationID", 
    "logging", 
    "partial", 
    "synchronizeDicts", 
    "typing", 
    "vehicles", 
    "viewitems"
  ]
}

### account_helpers.client_blueprints.ClientBlueprints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ClientBlueprints__itemsCache", 
    "_ClientBlueprints__onGetCacheResponse", 
    "_ClientBlueprints__onGetResponse", 
    "clear", 
    "convertBlueprintFragment", 
    "get", 
    "getCache", 
    "markFragmentsAsSeen", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.client_blueprints.ClientBlueprints._ClientBlueprints__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

### account_helpers.client_blueprints.ClientBlueprints._ClientBlueprints__onGetResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

### account_helpers.client_blueprints.ClientBlueprints.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

### account_helpers.client_blueprints.ClientBlueprints.convertBlueprintFragment

- Kind: method
- Signature: (self, fragmentTypeCD, position, requestedCount, usedNationalFragments, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

### account_helpers.client_blueprints.ClientBlueprints.get

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

### account_helpers.client_blueprints.ClientBlueprints.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

### account_helpers.client_blueprints.ClientBlueprints.markFragmentsAsSeen

- Kind: method
- Signature: (self, fragmentCDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

### account_helpers.client_blueprints.ClientBlueprints.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

### account_helpers.client_blueprints.ClientBlueprints.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

### account_helpers.client_blueprints.ClientBlueprints.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

### account_helpers.client_blueprints.ClientBlueprints.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

### account_helpers.client_blueprints.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### account_helpers.client_blueprints.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.client_blueprints.IItemsCache"
}

### account_helpers.client_blueprints.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_blueprints.IItemsCache"
}

### account_helpers.client_blueprints.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_blueprints.IItemsCache"
}

### account_helpers.client_blueprints.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.client_blueprints.IItemsCache"
}

### account_helpers.client_blueprints.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_blueprints.IItemsCache"
}

### account_helpers.client_blueprints.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_blueprints.IItemsCache"
}

### account_helpers.client_blueprints.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.client_blueprints.IItemsCache"
}

### account_helpers.client_blueprints._BLUEPRINT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.client_blueprints._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### account_helpers.client_blueprints.getFragmentNationID

- Kind: function
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.client_blueprints.partial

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

### account_helpers.client_blueprints.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.client_blueprints.viewitems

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

- account_helpers.client_blueprints.ClientBlueprints — DECLARES_METHOD → account_helpers.client_blueprints.ClientBlueprints._ClientBlueprints__onGetCacheResponse (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints — DECLARES_METHOD → account_helpers.client_blueprints.ClientBlueprints._ClientBlueprints__onGetResponse (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints — DECLARES_METHOD → account_helpers.client_blueprints.ClientBlueprints.clear (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints — DECLARES_METHOD → account_helpers.client_blueprints.ClientBlueprints.convertBlueprintFragment (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints — DECLARES_METHOD → account_helpers.client_blueprints.ClientBlueprints.get (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints — DECLARES_METHOD → account_helpers.client_blueprints.ClientBlueprints.getCache (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints — DECLARES_METHOD → account_helpers.client_blueprints.ClientBlueprints.markFragmentsAsSeen (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints — DECLARES_METHOD → account_helpers.client_blueprints.ClientBlueprints.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints — DECLARES_METHOD → account_helpers.client_blueprints.ClientBlueprints.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints — DECLARES_METHOD → account_helpers.client_blueprints.ClientBlueprints.setAccount (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints — DECLARES_METHOD → account_helpers.client_blueprints.ClientBlueprints.synchronize (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.client_blueprints.IItemsCache — DECLARES_METHOD → account_helpers.client_blueprints.IItemsCache.fini (Runtime class dictionary)
- account_helpers.client_blueprints.IItemsCache — DECLARES_METHOD → account_helpers.client_blueprints.IItemsCache.init (Runtime class dictionary)
- account_helpers.client_blueprints.IItemsCache — DECLARES_METHOD → account_helpers.client_blueprints.IItemsCache.onDisconnected (Runtime class dictionary)
- account_helpers.client_blueprints.IItemsCache — DECLARES_METHOD → account_helpers.client_blueprints.IItemsCache.update (Runtime class dictionary)
- account_helpers.client_blueprints.IItemsCache — DECLARES_PROPERTY → account_helpers.client_blueprints.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- account_helpers.client_blueprints.IItemsCache — DECLARES_PROPERTY → account_helpers.client_blueprints.IItemsCache.items (Runtime property descriptor)
- account_helpers.client_blueprints.IItemsCache — DECLARES_PROPERTY → account_helpers.client_blueprints.IItemsCache.waitForSync (Runtime property descriptor)
- account_helpers.client_blueprints.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- account_helpers.client_blueprints.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.client_blueprints — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.client_blueprints — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.client_blueprints — IMPORTS → helpers.dependency (Runtime module namespace reference)
- account_helpers.client_blueprints — IMPORTS → items.vehicles (Runtime module namespace reference)
- account_helpers.client_blueprints — IMPORTS → logging (Runtime module namespace reference)
- account_helpers.client_blueprints — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:05Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 27 relationships.
