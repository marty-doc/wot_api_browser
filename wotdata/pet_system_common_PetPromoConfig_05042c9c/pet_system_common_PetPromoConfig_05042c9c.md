# pet_system_common.PetPromoConfig runtime API

- Module: pet_system_common.PetPromoConfig
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:16Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### pet_system_common.PetPromoConfig

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "INVALID_PET_NAME_ID", 
    "PetPromoConfig", 
    "PetPromoConsts", 
    "PromoSource", 
    "absolute_import", 
    "typing"
  ]
}

### pet_system_common.PetPromoConfig.INVALID_PET_NAME_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### pet_system_common.PetPromoConfig.PetPromoConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getAvailablePets", 
    "getPets", 
    "getShopUrl", 
    "getSources", 
    "getUrl", 
    "isEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pet_system_common.PetPromoConfig.PetPromoConfig.getAvailablePets

- Kind: method
- Signature: (self, unlockedPetsIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.PetPromoConfig.PetPromoConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockedPetsIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetPromoConfig.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pet_system_common.PetPromoConfig.PetPromoConfig.getPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.PetPromoConfig.PetPromoConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetPromoConfig.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pet_system_common.PetPromoConfig.PetPromoConfig.getShopUrl

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.PetPromoConfig.PetPromoConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetPromoConfig.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pet_system_common.PetPromoConfig.PetPromoConfig.getSources

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.PetPromoConfig.PetPromoConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetPromoConfig.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pet_system_common.PetPromoConfig.PetPromoConfig.getUrl

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.PetPromoConfig.PetPromoConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetPromoConfig.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pet_system_common.PetPromoConfig.PetPromoConfig.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.PetPromoConfig.PetPromoConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetPromoConfig.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pet_system_common.PetPromoConfig.PetPromoConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CONFIG_NAME", 
    "INGAME_LINK", 
    "IS_ENABLED", 
    "PET", 
    "PETS", 
    "PET_ID", 
    "SHOP_URL", 
    "SOURCES", 
    "URL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pet_system_common.PetPromoConfig.PromoSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "QUEST_PROGRESSION", 
    "SHOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- pet_system_common.PetPromoConfig.PetPromoConfig — DECLARES_METHOD → pet_system_common.PetPromoConfig.PetPromoConfig.getAvailablePets (Runtime class dictionary)
- pet_system_common.PetPromoConfig.PetPromoConfig — DECLARES_METHOD → pet_system_common.PetPromoConfig.PetPromoConfig.getPets (Runtime class dictionary)
- pet_system_common.PetPromoConfig.PetPromoConfig — DECLARES_METHOD → pet_system_common.PetPromoConfig.PetPromoConfig.getShopUrl (Runtime class dictionary)
- pet_system_common.PetPromoConfig.PetPromoConfig — DECLARES_METHOD → pet_system_common.PetPromoConfig.PetPromoConfig.getSources (Runtime class dictionary)
- pet_system_common.PetPromoConfig.PetPromoConfig — DECLARES_METHOD → pet_system_common.PetPromoConfig.PetPromoConfig.getUrl (Runtime class dictionary)
- pet_system_common.PetPromoConfig.PetPromoConfig — DECLARES_METHOD → pet_system_common.PetPromoConfig.PetPromoConfig.isEnabled (Runtime class dictionary)
- pet_system_common.PetPromoConfig.PetPromoConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- pet_system_common.PetPromoConfig.PetPromoConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- pet_system_common.PetPromoConfig.PromoSource — INHERITS → __builtin__.object (Runtime class __bases__)
- pet_system_common.PetPromoConfig — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:16Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
