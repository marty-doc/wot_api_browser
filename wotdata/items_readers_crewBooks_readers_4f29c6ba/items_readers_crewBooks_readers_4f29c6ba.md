# items.readers.crewBooks_readers runtime API

- Module: items.readers.crewBooks_readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:48Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### items.readers.crewBooks_readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ResMgr", 
    "_copyPriceForItem", 
    "_readBookItem", 
    "_readBookTypeItem", 
    "_readCrewBooksCacheFromXMLSection", 
    "_readGroupTags", 
    "_readPriceForItem", 
    "_readPriceGroups", 
    "_xml", 
    "absolute_import", 
    "cb", 
    "crew_books_constants", 
    "intern", 
    "nations", 
    "os", 
    "readCrewBooksCacheFromXML", 
    "tankmen_components", 
    "vehicles"
  ]
}

### items.readers.crewBooks_readers._copyPriceForItem

- Kind: function
- Signature: (pricesDest, sourceCompactDescr, destCompactDescr, itemNotInShop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.crewBooks_readers._readBookItem

- Kind: function
- Signature: (pricesCache, cache, xmlCtx, section, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.crewBooks_readers._readBookTypeItem

- Kind: function
- Signature: (pricesCache, cache, xmlCtx, section, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.crewBooks_readers._readCrewBooksCacheFromXMLSection

- Kind: function
- Signature: (pricesCache, cache, xmlCtx, section, sectionName, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.crewBooks_readers._readGroupTags

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.crewBooks_readers._readPriceForItem

- Kind: function
- Signature: (pricesDest, xmlCtx, section, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.crewBooks_readers._readPriceGroups

- Kind: function
- Signature: (pricesCache, cache, xmlCtx, section, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.crewBooks_readers.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true
}

### items.readers.crewBooks_readers.readCrewBooksCacheFromXML

- Kind: function
- Signature: (pricesCache, cache, folder)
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

- items.readers.crewBooks_readers — IMPORTS → ResMgr (Runtime module namespace reference)
- items.readers.crewBooks_readers — IMPORTS → items._xml (Runtime module namespace reference)
- items.readers.crewBooks_readers — IMPORTS → items.components.crew_books_components (Runtime module namespace reference)
- items.readers.crewBooks_readers — IMPORTS → items.components.crew_books_constants (Runtime module namespace reference)
- items.readers.crewBooks_readers — IMPORTS → items.components.tankmen_components (Runtime module namespace reference)
- items.readers.crewBooks_readers — IMPORTS → items.vehicles (Runtime module namespace reference)
- items.readers.crewBooks_readers — IMPORTS → nations (Runtime module namespace reference)
- items.readers.crewBooks_readers — IMPORTS → os (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:48Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 8 relationships.
