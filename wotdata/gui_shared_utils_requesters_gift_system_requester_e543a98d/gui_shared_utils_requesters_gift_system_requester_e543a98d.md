# gui.shared.utils.requesters.gift_system_requester runtime API

- Module: gui.shared.utils.requesters.gift_system_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:45Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.gift_system_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "GiftSystemRequester", 
    "IGiftSystemRequester", 
    "absolute_import"
  ]
}

### gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

### gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_requestCache", 
    "isHistoryReady"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IGiftSystemRequester"
  ]
}

### gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester"
}

### gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester.isHistoryReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester"
}

### gui.shared.utils.requesters.gift_system_requester.IGiftSystemRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isHistoryReady"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.gift_system_requester.IGiftSystemRequester.isHistoryReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.gift_system_requester.IGiftSystemRequester"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester — DECLARES_METHOD → gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester.isHistoryReady (Runtime property descriptor)
- gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester — INHERITS → skeletons.gui.shared.utils.requesters.IGiftSystemRequester (Runtime class __bases__)
- gui.shared.utils.requesters.gift_system_requester.IGiftSystemRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.gift_system_requester.IGiftSystemRequester.isHistoryReady (Runtime property descriptor)
- gui.shared.utils.requesters.gift_system_requester.IGiftSystemRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.gift_system_requester — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:45Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 12 relationships.
