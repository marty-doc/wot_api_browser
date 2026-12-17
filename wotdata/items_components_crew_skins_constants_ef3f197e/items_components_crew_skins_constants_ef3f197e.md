# items.components.crew_skins_constants runtime API

- Module: items.components.crew_skins_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:02Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### items.components.crew_skins_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREW_SKINS_PRICE_GROUPS_XML_FILE", 
    "CREW_SKINS_XML_FILE", 
    "CREW_SKIN_PROPERTIES_MASKS", 
    "CREW_SKIN_RARITY", 
    "CrewSkinType", 
    "NO_CREW_SKIN_ID", 
    "NO_CREW_SKIN_SOUND_SET", 
    "TANKMAN_SEX"
  ]
}

### items.components.crew_skins_constants.CREW_SKINS_PRICE_GROUPS_XML_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.components.crew_skins_constants.CREW_SKINS_XML_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.components.crew_skins_constants.CREW_SKIN_PROPERTIES_MASKS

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

### items.components.crew_skins_constants.CREW_SKIN_RARITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "EPIC", 
    "RARE"
  ], 
  "bases": []
}

### items.components.crew_skins_constants.CrewSkinType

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

### items.components.crew_skins_constants.NO_CREW_SKIN_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.crew_skins_constants.NO_CREW_SKIN_SOUND_SET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.components.crew_skins_constants.TANKMAN_SEX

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

### items.components.crew_skins_constants.TANKMAN_SEX.getTankmanSex

- Kind: method
- Signature: (tmanDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.crew_skins_constants.TANKMAN_SEX", 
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

- items.components.crew_skins_constants.TANKMAN_SEX — DECLARES_METHOD → items.components.crew_skins_constants.TANKMAN_SEX.getTankmanSex (Runtime class dictionary)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:02Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 1 relationships.
