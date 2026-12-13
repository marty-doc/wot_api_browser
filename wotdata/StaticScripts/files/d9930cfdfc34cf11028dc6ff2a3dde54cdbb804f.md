# Static script analysis

- Source: scripts/common/items/components/crew_books_constants.pyc
- Source type: loose
- Package: 
- SHA-1: 5a65a5ff17069b74a28190e8de596480e8c25983
- Status: **BYTECODE_DECOMPILED**
- Module: crew_books_constants

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- CREW_BOOKS_XML_FILE — assignment (line 4)
- CREW_BOOKS_PRICE_GROUPS_XML_FILE — assignment (line 5)
- CREW_BOOK_TYPES_XML_FILE — assignment (line 6)
- CREW_BOOK_DISPLAYED_AWARDS_COUNT — assignment (line 7)
- CREW_BOOK_PROPERTIES_MASKS — class (line 9)
- CREW_BOOK_PROPERTIES_MASKS.FULL_CREW — assignment (line 10)
- CREW_BOOK_PROPERTIES_MASKS.ROLE_LEVEL — assignment (line 11)
- CREW_BOOK_PROPERTIES_MASKS.SPECIALIZATION — assignment (line 12)
- CREW_BOOK_PROPERTIES_MASKS.EMPTY_MASK — assignment (line 13)
- CREW_BOOK_PROPERTIES_MASKS.ALL — assignment (line 14)
- CrewBookCacheType — class (line 17)
- CrewBookCacheType.CREW_BOOK — assignment (line 18)
- CrewBookCacheType.ITEM_GROUP — assignment (line 19)
- CrewBookCacheType.RANGE — assignment (line 20)
- CREW_BOOK_RARITY — class (line 23)
- CREW_BOOK_RARITY.CREW_COMMON — assignment (line 24)
- CREW_BOOK_RARITY.CREW_RARE — assignment (line 25)
- CREW_BOOK_RARITY.CREW_EPIC — assignment (line 26)
- CREW_BOOK_RARITY.PERSONAL — assignment (line 27)
- CREW_BOOK_RARITY.UNIVERSAL — assignment (line 28)
- CREW_BOOK_RARITY.UNIVERSAL_GUIDE — assignment (line 29)
- CREW_BOOK_RARITY.UNIVERSAL_BROCHURE — assignment (line 30)
- CREW_BOOK_RARITY.ALL_TYPES — assignment (line 31)
- CREW_BOOK_RARITY.NO_NATION_TYPES — assignment (line 38)
- CREW_BOOK_RARITY.ORDER — assignment (line 42)
- CREW_BOOK_SPREAD — class (line 45)
- CREW_BOOK_SPREAD.CREW_BOOK — assignment (line 46)
- CREW_BOOK_SPREAD.PERSONAL_BOOK — assignment (line 47)
- CREW_BOOK_SPREAD.CREW_BOOK_NO_NATION — assignment (line 48)
- CREW_BOOK_SPREAD.ALL_SPREADS — assignment (line 49)

## Imports and inheritance

- crew_books_constants -> __future__ (IMPORTS, line 2)
- crew_books_constants -> builtins (IMPORTS, line 3)

## Function and method calls

- CREW_BOOK_RARITY -> dict (line 42)
- CREW_BOOK_RARITY -> zip (line 42)
- CREW_BOOK_RARITY -> range (line 42)
- CREW_BOOK_RARITY -> len (line 42)

## Attribute access


## Control flow and exception handling


## Name references

- FULL_CREW in CREW_BOOK_PROPERTIES_MASKS (line 14)
- ROLE_LEVEL in CREW_BOOK_PROPERTIES_MASKS (line 14)
- SPECIALIZATION in CREW_BOOK_PROPERTIES_MASKS (line 14)
- CREW_BOOK in CrewBookCacheType (line 20)
- ITEM_GROUP in CrewBookCacheType (line 20)
- CREW_COMMON in CREW_BOOK_RARITY (line 31)
- CREW_RARE in CREW_BOOK_RARITY (line 32)
- CREW_EPIC in CREW_BOOK_RARITY (line 33)
- PERSONAL in CREW_BOOK_RARITY (line 34)
- UNIVERSAL_BROCHURE in CREW_BOOK_RARITY (line 35)
- UNIVERSAL_GUIDE in CREW_BOOK_RARITY (line 36)
- UNIVERSAL in CREW_BOOK_RARITY (line 37)
- PERSONAL in CREW_BOOK_RARITY (line 38)
- UNIVERSAL in CREW_BOOK_RARITY (line 39)
- UNIVERSAL_GUIDE in CREW_BOOK_RARITY (line 40)
- UNIVERSAL_BROCHURE in CREW_BOOK_RARITY (line 41)
- dict in CREW_BOOK_RARITY (line 42)
- zip in CREW_BOOK_RARITY (line 42)
- ALL_TYPES in CREW_BOOK_RARITY (line 42)
- range in CREW_BOOK_RARITY (line 42)
- len in CREW_BOOK_RARITY (line 42)
- ALL_TYPES in CREW_BOOK_RARITY (line 42)
- CREW_BOOK in CREW_BOOK_SPREAD (line 49)
- PERSONAL_BOOK in CREW_BOOK_SPREAD (line 49)
- CREW_BOOK_NO_NATION in CREW_BOOK_SPREAD (line 49)
