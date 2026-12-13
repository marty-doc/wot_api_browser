# items.readers.crewSkins_readers runtime API

- Module: items.readers.crewSkins_readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:48Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### items.readers.crewSkins_readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "REGIONAL_REALMS", 
    "ResMgr", 
    "_copyPriceForItem", 
    "_readCrewSkinsCacheFromXMLSection", 
    "_readGroupTags", 
    "_readPriceForItem", 
    "_readPriceGroups", 
    "_readSkinItem", 
    "_xml", 
    "absolute_import", 
    "cc", 
    "crew_skins_constants", 
    "intern", 
    "nations", 
    "os", 
    "readCrewSkinsCacheFromXML", 
    "tankmen_components", 
    "vehicles"
  ]
}

### items.readers.crewSkins_readers._copyPriceForItem

- Kind: function
- Signature: (pricesDest, sourceCompactDescr, destCompactDescr, itemNotInShop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.crewSkins_readers._readCrewSkinsCacheFromXMLSection

- Kind: function
- Signature: (pricesCache, cache, xmlCtx, section, sectionName, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.crewSkins_readers._readGroupTags

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.crewSkins_readers._readPriceForItem

- Kind: function
- Signature: (pricesDest, xmlCtx, section, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.crewSkins_readers._readPriceGroups

- Kind: function
- Signature: (pricesCache, cache, xmlCtx, section, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.crewSkins_readers._readSkinItem

- Kind: function
- Signature: (pricesCache, cache, xmlCtx, section, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.crewSkins_readers.intern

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

### items.readers.crewSkins_readers.readCrewSkinsCacheFromXML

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

- items.readers.crewSkins_readers — IMPORTS → ResMgr (Runtime module namespace reference)
- items.readers.crewSkins_readers — IMPORTS → items._xml (Runtime module namespace reference)
- items.readers.crewSkins_readers — IMPORTS → items.components.crew_skins_components (Runtime module namespace reference)
- items.readers.crewSkins_readers — IMPORTS → items.components.crew_skins_constants (Runtime module namespace reference)
- items.readers.crewSkins_readers — IMPORTS → items.components.tankmen_components (Runtime module namespace reference)
- items.readers.crewSkins_readers — IMPORTS → items.vehicles (Runtime module namespace reference)
- items.readers.crewSkins_readers — IMPORTS → nations (Runtime module namespace reference)
- items.readers.crewSkins_readers — IMPORTS → os (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:48Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
