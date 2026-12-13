# gui.shared.utils.requesters.offers_requester runtime API

- Module: gui.shared.utils.requesters.offers_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:45Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.offers_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "IOffersRequester", 
    "OffersRequester", 
    "absolute_import"
  ]
}

### gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester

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

### gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.offers_requester.IOffersRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getReceivedGifts", 
    "isBannerSeen"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.offers_requester.IOffersRequester.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.offers_requester.IOffersRequester"
}

### gui.shared.utils.requesters.offers_requester.IOffersRequester.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.offers_requester.IOffersRequester"
}

### gui.shared.utils.requesters.offers_requester.OffersRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OffersRequester__getOffer", 
    "_requestCache", 
    "getReceivedGifts", 
    "isBannerSeen"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IOffersRequester"
  ]
}

### gui.shared.utils.requesters.offers_requester.OffersRequester._OffersRequester__getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.offers_requester.OffersRequester"
}

### gui.shared.utils.requesters.offers_requester.OffersRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.offers_requester.OffersRequester"
}

### gui.shared.utils.requesters.offers_requester.OffersRequester.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.offers_requester.OffersRequester"
}

### gui.shared.utils.requesters.offers_requester.OffersRequester.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.offers_requester.OffersRequester"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.offers_requester.IOffersRequester — DECLARES_METHOD → gui.shared.utils.requesters.offers_requester.IOffersRequester.getReceivedGifts (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.IOffersRequester — DECLARES_METHOD → gui.shared.utils.requesters.offers_requester.IOffersRequester.isBannerSeen (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.IOffersRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.offers_requester.OffersRequester — DECLARES_METHOD → gui.shared.utils.requesters.offers_requester.OffersRequester._OffersRequester__getOffer (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.OffersRequester — DECLARES_METHOD → gui.shared.utils.requesters.offers_requester.OffersRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.OffersRequester — DECLARES_METHOD → gui.shared.utils.requesters.offers_requester.OffersRequester.getReceivedGifts (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.OffersRequester — DECLARES_METHOD → gui.shared.utils.requesters.offers_requester.OffersRequester.isBannerSeen (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.OffersRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.offers_requester.OffersRequester — INHERITS → skeletons.gui.shared.utils.requesters.IOffersRequester (Runtime class __bases__)
- gui.shared.utils.requesters.offers_requester — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:45Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 15 relationships.
