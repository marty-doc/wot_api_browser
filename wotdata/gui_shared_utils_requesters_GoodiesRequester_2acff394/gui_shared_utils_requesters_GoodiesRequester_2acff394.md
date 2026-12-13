# gui.shared.utils.requesters.GoodiesRequester runtime API

- Module: gui.shared.utils.requesters.GoodiesRequester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:45Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.GoodiesRequester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "GoodieVariable", 
    "GoodiesRequester", 
    "IGoodiesRequester", 
    "_ClanReserveInfo", 
    "absolute_import", 
    "iteritems", 
    "namedtuple"
  ]
}

### gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester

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

### gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GoodieVariable(state, finishTime, count, expirations)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "expirations", 
    "finishTime", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GoodieVariable object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GoodieVariable object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.expirations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.finishTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

### gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "getActiveClanReserves", 
    "goodies"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IGoodiesRequester"
  ]
}

### gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester"
}

### gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester"
}

### gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester.getActiveClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester"
}

### gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester.goodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester"
}

### gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getActiveClanReserves", 
    "goodies"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester.getActiveClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester"
}

### gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester.goodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester"
}

### gui.shared.utils.requesters.GoodiesRequester._ClanReserveInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.utils.requesters.GoodiesRequester._ClanReserveInfo"
  ]
}

### gui.shared.utils.requesters.GoodiesRequester.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.GoodiesRequester.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._make (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._replace (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable — DECLARES_PROPERTY → gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.count (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable — DECLARES_PROPERTY → gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.expirations (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable — DECLARES_PROPERTY → gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.finishTime (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable — DECLARES_PROPERTY → gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.state (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester.getActiveClanReserves (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester — INHERITS → skeletons.gui.shared.utils.requesters.IGoodiesRequester (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester.getActiveClanReserves (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester._ClanReserveInfo — INHERITS → gui.shared.utils.requesters.GoodiesRequester._ClanReserveInfo (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:45Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 24 relationships.
