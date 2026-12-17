# items.components.crew_skins_components runtime API

- Module: items.components.crew_skins_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:01Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### items.components.crew_skins_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CREW_SKIN_PROPERTIES_MASKS", 
    "CrewSkin", 
    "CrewSkinType", 
    "CrewSkinsCache", 
    "PriceGroup", 
    "TANKMAN_SEX", 
    "absolute_import", 
    "items", 
    "nations"
  ]
}

### items.components.crew_skins_components.CREW_SKIN_PROPERTIES_MASKS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EMPTY_MASK", 
    "NATION", 
    "SEX"
  ], 
  "bases": []
}

### items.components.crew_skins_components.CrewSkin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "compactDescr", 
    "description", 
    "firstNameID", 
    "historical", 
    "iconID", 
    "id", 
    "itemType", 
    "lastNameID", 
    "nation", 
    "priceGroup", 
    "priceGroupTags", 
    "rarity", 
    "realms", 
    "sex", 
    "soundSetID", 
    "tags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.crew_skins_components.CrewSkin.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.crew_skins_components.CrewSkin"
}

### items.components.crew_skins_components.CrewSkinType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CREW_SKIN", 
    "ITEM_GROUP", 
    "RANGE"
  ], 
  "bases": []
}

### items.components.crew_skins_components.CrewSkinsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_validateItem", 
    "itemToPriceGroup", 
    "priceGroupNames", 
    "priceGroupTags", 
    "priceGroups", 
    "skins", 
    "validateCrewSkin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.crew_skins_components.CrewSkinsCache._validateItem

- Kind: method
- Signature: (tmanDescr, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.crew_skins_components.CrewSkinsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tmanDescr", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/crew_skins_components.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.crew_skins_components.CrewSkinsCache.validateCrewSkin

- Kind: method
- Signature: (self, tmanDescr, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.crew_skins_components.CrewSkinsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tmanDescr", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/crew_skins_components.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.crew_skins_components.PriceGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### items.components.crew_skins_components.PriceGroup.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.crew_skins_components.PriceGroup"
}

### items.components.crew_skins_components.TANKMAN_SEX

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "AVAILABLE", 
    "FEMALE", 
    "MALE", 
    "NONE", 
    "getTankmanSex"
  ], 
  "bases": []
}

### items.components.crew_skins_components.TANKMAN_SEX.getTankmanSex

- Kind: method
- Signature: (tmanDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.crew_skins_components.TANKMAN_SEX", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tmanDescr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/items/components/crew_skins_constants.py", 
    "first_line": 34, 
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

- items.components.crew_skins_components.CrewSkinsCache — DECLARES_METHOD → items.components.crew_skins_components.CrewSkinsCache._validateItem (Runtime class dictionary)
- items.components.crew_skins_components.CrewSkinsCache — DECLARES_METHOD → items.components.crew_skins_components.CrewSkinsCache.validateCrewSkin (Runtime class dictionary)
- items.components.crew_skins_components.CrewSkinsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.crew_skins_components.CrewSkin — DECLARES_PROPERTY → items.components.crew_skins_components.CrewSkin.compactDescr (Runtime property descriptor)
- items.components.crew_skins_components.CrewSkin — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.crew_skins_components.PriceGroup — DECLARES_PROPERTY → items.components.crew_skins_components.PriceGroup.compactDescr (Runtime property descriptor)
- items.components.crew_skins_components.PriceGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.crew_skins_components.TANKMAN_SEX — DECLARES_METHOD → items.components.crew_skins_components.TANKMAN_SEX.getTankmanSex (Runtime class dictionary)
- items.components.crew_skins_components — IMPORTS → items (Runtime module namespace reference)
- items.components.crew_skins_components — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:01Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 10 relationships.
