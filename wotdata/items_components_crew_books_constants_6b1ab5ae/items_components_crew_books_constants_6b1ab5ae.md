# items.components.crew_books_constants runtime API

- Module: items.components.crew_books_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:01Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### items.components.crew_books_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CREW_BOOKS_PRICE_GROUPS_XML_FILE", 
    "CREW_BOOKS_XML_FILE", 
    "CREW_BOOK_DISPLAYED_AWARDS_COUNT", 
    "CREW_BOOK_PROPERTIES_MASKS", 
    "CREW_BOOK_RARITY", 
    "CREW_BOOK_SPREAD", 
    "CREW_BOOK_TYPES_XML_FILE", 
    "CrewBookCacheType", 
    "absolute_import", 
    "range"
  ]
}

### items.components.crew_books_constants.CREW_BOOKS_PRICE_GROUPS_XML_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.components.crew_books_constants.CREW_BOOKS_XML_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.components.crew_books_constants.CREW_BOOK_DISPLAYED_AWARDS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.crew_books_constants.CREW_BOOK_PROPERTIES_MASKS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "EMPTY_MASK", 
    "FULL_CREW", 
    "ROLE_LEVEL", 
    "SPECIALIZATION"
  ], 
  "bases": []
}

### items.components.crew_books_constants.CREW_BOOK_RARITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL_TYPES", 
    "CREW_COMMON", 
    "CREW_EPIC", 
    "CREW_RARE", 
    "NO_NATION_TYPES", 
    "ORDER", 
    "PERSONAL", 
    "UNIVERSAL", 
    "UNIVERSAL_BROCHURE", 
    "UNIVERSAL_GUIDE"
  ], 
  "bases": []
}

### items.components.crew_books_constants.CREW_BOOK_SPREAD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL_SPREADS", 
    "CREW_BOOK", 
    "CREW_BOOK_NO_NATION", 
    "PERSONAL_BOOK"
  ], 
  "bases": []
}

### items.components.crew_books_constants.CREW_BOOK_TYPES_XML_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.components.crew_books_constants.CrewBookCacheType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CREW_BOOK", 
    "ITEM_GROUP", 
    "RANGE"
  ], 
  "bases": []
}

### items.components.crew_books_constants.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### items.components.crew_books_constants.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.crew_books_constants.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.crew_books_constants.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.crew_books_constants.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.crew_books_constants.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.crew_books_constants.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.crew_books_constants.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.crew_books_constants.range"
}

### items.components.crew_books_constants.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.crew_books_constants.range"
}

### items.components.crew_books_constants.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.crew_books_constants.range"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.crew_books_constants.range — DECLARES_METHOD → items.components.crew_books_constants.range._newrange__getitem_slice (Runtime class dictionary)
- items.components.crew_books_constants.range — DECLARES_METHOD → items.components.crew_books_constants.range.count (Runtime class dictionary)
- items.components.crew_books_constants.range — DECLARES_METHOD → items.components.crew_books_constants.range.index (Runtime class dictionary)
- items.components.crew_books_constants.range — DECLARES_PROPERTY → items.components.crew_books_constants.range.start (Runtime property descriptor)
- items.components.crew_books_constants.range — DECLARES_PROPERTY → items.components.crew_books_constants.range.step (Runtime property descriptor)
- items.components.crew_books_constants.range — DECLARES_PROPERTY → items.components.crew_books_constants.range.stop (Runtime property descriptor)
- items.components.crew_books_constants.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:01Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 7 relationships.
