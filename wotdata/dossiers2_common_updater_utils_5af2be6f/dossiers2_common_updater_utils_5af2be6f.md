# dossiers2.common.updater_utils runtime API

- Module: dossiers2.common.updater_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:02Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### dossiers2.common.updater_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "absolute_import", 
    "addBlock", 
    "addRecords", 
    "buildAllRecordsFormat", 
    "buildBlocksLayout", 
    "buildLayoutWithFormat", 
    "buildRecordsPacking", 
    "getBinarySetValue", 
    "getBlockCompDescr", 
    "getBlockSize", 
    "getDictBlockRecordValues", 
    "getHeader", 
    "getNewBinarySetBlockValues", 
    "getNewStaticSizeBlockValues", 
    "getStaticSizeBlockRecordValues", 
    "removeBlock", 
    "removeRecords", 
    "setBlockCompDescr", 
    "setStaticSizeBlockRecordValues", 
    "setVersion", 
    "struct", 
    "updateBinaryBlockRecords", 
    "updateDictRecords", 
    "updateStaticSizeBlockRecords", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

### dossiers2.common.updater_utils.addBlock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.addRecords

- Kind: function
- Signature: (updateCtx, block, recordFormats, defaults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.buildAllRecordsFormat

- Kind: function
- Signature: (block, recordsInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.buildBlocksLayout

- Kind: function
- Signature: (buildersLayout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.buildLayoutWithFormat

- Kind: function
- Signature: (block, layout, recordsInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.buildRecordsPacking

- Kind: function
- Signature: (records, layout, formats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.getBinarySetValue

- Kind: function
- Signature: (updateCtx, block, byteNum, bitNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.getBlockCompDescr

- Kind: function
- Signature: (updateCtx, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.getBlockSize

- Kind: function
- Signature: (updateCtx, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.getDictBlockRecordValues

- Kind: function
- Signature: (updateCtx, block, keyFormat, valueFormat)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.getHeader

- Kind: function
- Signature: (updateCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.getNewBinarySetBlockValues

- Kind: function
- Signature: (layout, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.getNewStaticSizeBlockValues

- Kind: function
- Signature: (layoutWithFormat, defaults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.getStaticSizeBlockRecordValues

- Kind: function
- Signature: (updateCtx, block, recordsPacking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.removeBlock

- Kind: function
- Signature: (updateCtx, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.removeRecords

- Kind: function
- Signature: (updateCtx, block, recordsPacking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.setBlockCompDescr

- Kind: function
- Signature: (updateCtx, block, blockCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.setStaticSizeBlockRecordValues

- Kind: function
- Signature: (updateCtx, block, recordsPacking, recordsValues)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.setVersion

- Kind: function
- Signature: (updateCtx, version)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.updateBinaryBlockRecords

- Kind: function
- Signature: (updateCtx, block, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.updateDictRecords

- Kind: function
- Signature: (updateCtx, block, keyFormat, valueFormat, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.updateStaticSizeBlockRecords

- Kind: function
- Signature: (updateCtx, block, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.updater_utils.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 9, 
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

- dossiers2.common.updater_utils.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.common.updater_utils — IMPORTS → struct (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:14Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 2 relationships.
