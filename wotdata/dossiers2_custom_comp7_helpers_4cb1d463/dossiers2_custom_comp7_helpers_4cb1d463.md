# dossiers2.custom.comp7_helpers runtime API

- Module: dossiers2.custom.comp7_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:15Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### dossiers2.custom.comp7_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "CUT_SEASON_KEY", 
    "MAX_SEASON_KEY", 
    "SEASON_KEY", 
    "absolute_import", 
    "addRecords", 
    "addSeasonRecord", 
    "archiveCutSeasons", 
    "archiveMaxSeasons", 
    "archiveSeasons", 
    "clearCutSeasonsRecords", 
    "clearSeasonsRecords", 
    "collections", 
    "getCutSeasonsRecords", 
    "getDictBlockRecordValues", 
    "getMaxSeasonsValues", 
    "getSeasonsRecords", 
    "getStaticSizeBlockRecordValues", 
    "getSumSeasonsValues", 
    "operator", 
    "prepareArchiveCutSeasonsRecords", 
    "prepareArchiveSeasonsRecords", 
    "reduce", 
    "removeRecords", 
    "updateDictRecords", 
    "updateStaticSizeBlockRecords", 
    "viewitems"
  ]
}

### dossiers2.custom.comp7_helpers.CUT_SEASON_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.comp7_helpers.MAX_SEASON_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.comp7_helpers.SEASON_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.comp7_helpers.addRecords

- Kind: function
- Signature: (updateCtx, block, recordFormats, defaults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.addSeasonRecord

- Kind: function
- Signature: (updateCtx, seasonKey, fields, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.archiveCutSeasons

- Kind: function
- Signature: (archiveName, seasonsNumber, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.archiveMaxSeasons

- Kind: function
- Signature: (archiveName, seasonsNumber, ctx, maxSeasonsPacking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.archiveSeasons

- Kind: function
- Signature: (archiveName, seasonsNumber, ctx, seasonsPacking, seasonsNewPacking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.clearCutSeasonsRecords

- Kind: function
- Signature: (seasonsNumber, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.clearSeasonsRecords

- Kind: function
- Signature: (seasonsNumber, seasonsKey, ctx, packing)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.getCutSeasonsRecords

- Kind: function
- Signature: (seasonKey, seasonsNumber, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.getDictBlockRecordValues

- Kind: function
- Signature: (updateCtx, block, keyFormat, valueFormat)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.getMaxSeasonsValues

- Kind: function
- Signature: (seasonsValues)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.getSeasonsRecords

- Kind: function
- Signature: (seasonKey, seasonsNumber, ctx, packing)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.getStaticSizeBlockRecordValues

- Kind: function
- Signature: (updateCtx, block, recordsPacking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.getSumSeasonsValues

- Kind: function
- Signature: (seasonsValues)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.prepareArchiveCutSeasonsRecords

- Kind: function
- Signature: (cutSeasonsValues)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.prepareArchiveSeasonsRecords

- Kind: function
- Signature: (values, packing)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.reduce

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.removeRecords

- Kind: function
- Signature: (updateCtx, block, recordsPacking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.updateDictRecords

- Kind: function
- Signature: (updateCtx, block, keyFormat, valueFormat, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.updateStaticSizeBlockRecords

- Kind: function
- Signature: (updateCtx, block, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.comp7_helpers.viewitems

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

- dossiers2.custom.comp7_helpers — IMPORTS → collections (Runtime module namespace reference)
- dossiers2.custom.comp7_helpers — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:15Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 2 relationships.
