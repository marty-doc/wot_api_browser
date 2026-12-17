# items.readers.crewSkins_readers runtime API

- Module: items.readers.crewSkins_readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:28Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### items.readers.crewSkins_readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "pricesDest", 
      "sourceCompactDescr", 
      "destCompactDescr", 
      "itemNotInShop"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/crewSkins_readers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.crewSkins_readers._readCrewSkinsCacheFromXMLSection

- Kind: function
- Signature: (pricesCache, cache, xmlCtx, section, sectionName, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "pricesCache", 
      "cache", 
      "xmlCtx", 
      "section", 
      "sectionName", 
      "storage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/crewSkins_readers.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.crewSkins_readers._readGroupTags

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/crewSkins_readers.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.crewSkins_readers._readPriceForItem

- Kind: function
- Signature: (pricesDest, xmlCtx, section, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "pricesDest", 
      "xmlCtx", 
      "section", 
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/crewSkins_readers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.crewSkins_readers._readPriceGroups

- Kind: function
- Signature: (pricesCache, cache, xmlCtx, section, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "pricesCache", 
      "cache", 
      "xmlCtx", 
      "section", 
      "sectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/crewSkins_readers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.crewSkins_readers._readSkinItem

- Kind: function
- Signature: (pricesCache, cache, xmlCtx, section, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "pricesCache", 
      "cache", 
      "xmlCtx", 
      "section", 
      "storage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/crewSkins_readers.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "intern(string) -> string\n\n``Intern'' the given string.  This enters the string in the (global)\ntable of interned strings whose purpose is to speed up dictionary lookups.\nReturn the string itself or the previously interned string object with the\nsame value.", 
    "kind": "native_callable"
  }
}

### items.readers.crewSkins_readers.readCrewSkinsCacheFromXML

- Kind: function
- Signature: (pricesCache, cache, folder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "pricesCache", 
      "cache", 
      "folder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/crewSkins_readers.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T12:58:28Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
