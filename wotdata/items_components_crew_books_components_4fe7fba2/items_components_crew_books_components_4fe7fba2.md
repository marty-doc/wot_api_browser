# items.components.crew_books_components runtime API

- Module: items.components.crew_books_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:42Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### items.components.crew_books_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CREW_BOOK_RARITY", 
    "CrewBook", 
    "CrewBookCacheType", 
    "CrewBooksCache", 
    "PriceGroup", 
    "absolute_import", 
    "items", 
    "nations"
  ]
}

### items.components.crew_books_components.CREW_BOOK_RARITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### items.components.crew_books_components.CrewBook

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "compactDescr", 
    "description", 
    "getExtensionLessIcon", 
    "getUserName", 
    "iconID", 
    "id", 
    "itemType", 
    "itemTypeName", 
    "level", 
    "name", 
    "nation", 
    "priceGroup", 
    "priceGroupTags", 
    "tags", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.crew_books_components.CrewBook.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.crew_books_components.CrewBook"
}

### items.components.crew_books_components.CrewBook.getExtensionLessIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.crew_books_components.CrewBook"
}

### items.components.crew_books_components.CrewBook.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.crew_books_components.CrewBook"
}

### items.components.crew_books_components.CrewBook.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.crew_books_components.CrewBook"
}

### items.components.crew_books_components.CrewBook.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.crew_books_components.CrewBook"
}

### items.components.crew_books_components.CrewBookCacheType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CREW_BOOK", 
    "ITEM_GROUP", 
    "RANGE"
  ], 
  "bases": []
}

### items.components.crew_books_components.CrewBooksCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "books", 
    "getCrewBookExp", 
    "itemToPriceGroup", 
    "priceGroupNames", 
    "priceGroupTags", 
    "priceGroups", 
    "rarityGroups", 
    "validateBookPersonality", 
    "validateCrewBookNation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.crew_books_components.CrewBooksCache.getCrewBookExp

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.crew_books_components.CrewBooksCache"
}

### items.components.crew_books_components.CrewBooksCache.validateBookPersonality

- Kind: method
- Signature: (self, itemId, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.crew_books_components.CrewBooksCache"
}

### items.components.crew_books_components.CrewBooksCache.validateCrewBookNation

- Kind: method
- Signature: (self, itemId, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.crew_books_components.CrewBooksCache"
}

### items.components.crew_books_components.PriceGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "compactDescr", 
    "id", 
    "itemType", 
    "name", 
    "notInShop", 
    "price", 
    "tags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.crew_books_components.PriceGroup.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.crew_books_components.PriceGroup"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.crew_books_components.CrewBooksCache — DECLARES_METHOD → items.components.crew_books_components.CrewBooksCache.getCrewBookExp (Runtime class dictionary)
- items.components.crew_books_components.CrewBooksCache — DECLARES_METHOD → items.components.crew_books_components.CrewBooksCache.validateBookPersonality (Runtime class dictionary)
- items.components.crew_books_components.CrewBooksCache — DECLARES_METHOD → items.components.crew_books_components.CrewBooksCache.validateCrewBookNation (Runtime class dictionary)
- items.components.crew_books_components.CrewBooksCache — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.crew_books_components.CrewBook — DECLARES_METHOD → items.components.crew_books_components.CrewBook.getExtensionLessIcon (Runtime class dictionary)
- items.components.crew_books_components.CrewBook — DECLARES_METHOD → items.components.crew_books_components.CrewBook.getUserName (Runtime class dictionary)
- items.components.crew_books_components.CrewBook — DECLARES_PROPERTY → items.components.crew_books_components.CrewBook.compactDescr (Runtime property descriptor)
- items.components.crew_books_components.CrewBook — DECLARES_PROPERTY → items.components.crew_books_components.CrewBook.itemTypeName (Runtime property descriptor)
- items.components.crew_books_components.CrewBook — DECLARES_PROPERTY → items.components.crew_books_components.CrewBook.level (Runtime property descriptor)
- items.components.crew_books_components.CrewBook — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.crew_books_components.PriceGroup — DECLARES_PROPERTY → items.components.crew_books_components.PriceGroup.compactDescr (Runtime property descriptor)
- items.components.crew_books_components.PriceGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.crew_books_components — IMPORTS → items (Runtime module namespace reference)
- items.components.crew_books_components — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:42Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 14 relationships.
