# gui.shared.utils.requesters.anonymizer_requester runtime API

- Module: gui.shared.utils.requesters.anonymizer_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:43Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.anonymizer_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "AnonymizerRequester", 
    "BigWorld", 
    "IAnonymizerRequester", 
    "absolute_import", 
    "typing"
  ]
}

### gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester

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

### gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_requestCache", 
    "contactsFeedback", 
    "isPlayerAnonymized"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IAnonymizerRequester"
  ]
}

### gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester"
}

### gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester.contactsFeedback

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester"
}

### gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester.isPlayerAnonymized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester"
}

### gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contactsFeedback", 
    "isPlayerAnonymized"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester.contactsFeedback

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester"
}

### gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester.isPlayerAnonymized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester — DECLARES_METHOD → gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester.contactsFeedback (Runtime property descriptor)
- gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester.isPlayerAnonymized (Runtime property descriptor)
- gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester — INHERITS → skeletons.gui.shared.utils.requesters.IAnonymizerRequester (Runtime class __bases__)
- gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester.contactsFeedback (Runtime property descriptor)
- gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester.isPlayerAnonymized (Runtime property descriptor)
- gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.anonymizer_requester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.anonymizer_requester — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:43Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 15 relationships.
