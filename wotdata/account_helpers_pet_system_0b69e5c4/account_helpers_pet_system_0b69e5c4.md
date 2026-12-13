# account_helpers.pet_system runtime API

- Module: account_helpers.pet_system
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:44Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### account_helpers.pet_system

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AccountCommands", 
    "PETS_SYSTEM_PDATA_KEY", 
    "PetSystem", 
    "SYNERGY_POINTS_TYPE", 
    "SYNERGY_POINTS_TYPE_TO_IDX", 
    "_getProxy", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts", 
    "typing"
  ]
}

### account_helpers.pet_system.PETS_SYSTEM_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.pet_system.PetSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_PetSystem__onGetCacheResponse", 
    "activateEventDev", 
    "addFirstClickSynergy", 
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "getCache", 
    "interactWithEvent", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "selectActiveBonus", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.pet_system.PetSystem._PetSystem__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

### account_helpers.pet_system.PetSystem.activateEventDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

### account_helpers.pet_system.PetSystem.addFirstClickSynergy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

### account_helpers.pet_system.PetSystem.addPetDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

### account_helpers.pet_system.PetSystem.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

### account_helpers.pet_system.PetSystem.buyPet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

### account_helpers.pet_system.PetSystem.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

### account_helpers.pet_system.PetSystem.interactWithEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

### account_helpers.pet_system.PetSystem.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

### account_helpers.pet_system.PetSystem.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

### account_helpers.pet_system.PetSystem.selectActiveBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

### account_helpers.pet_system.PetSystem.selectActivePet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

### account_helpers.pet_system.PetSystem.selectPetName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

### account_helpers.pet_system.PetSystem.selectPetStateBehavior

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

### account_helpers.pet_system.PetSystem.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

### account_helpers.pet_system.SYNERGY_POINTS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "EVENT_INTERACTION", 
    "FIRST_CLICK", 
    "SERVER_ONLY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.pet_system._getProxy

- Kind: function
- Signature: (callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.pet_system.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.pet_system.synchronizeDicts

- Kind: function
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

- account_helpers.pet_system.PetSystem — DECLARES_METHOD → account_helpers.pet_system.PetSystem._PetSystem__onGetCacheResponse (Runtime class dictionary)
- account_helpers.pet_system.PetSystem — DECLARES_METHOD → account_helpers.pet_system.PetSystem.activateEventDev (Runtime class dictionary)
- account_helpers.pet_system.PetSystem — DECLARES_METHOD → account_helpers.pet_system.PetSystem.addFirstClickSynergy (Runtime class dictionary)
- account_helpers.pet_system.PetSystem — DECLARES_METHOD → account_helpers.pet_system.PetSystem.addPetDev (Runtime class dictionary)
- account_helpers.pet_system.PetSystem — DECLARES_METHOD → account_helpers.pet_system.PetSystem.addSynergyDev (Runtime class dictionary)
- account_helpers.pet_system.PetSystem — DECLARES_METHOD → account_helpers.pet_system.PetSystem.buyPet (Runtime class dictionary)
- account_helpers.pet_system.PetSystem — DECLARES_METHOD → account_helpers.pet_system.PetSystem.getCache (Runtime class dictionary)
- account_helpers.pet_system.PetSystem — DECLARES_METHOD → account_helpers.pet_system.PetSystem.interactWithEvent (Runtime class dictionary)
- account_helpers.pet_system.PetSystem — DECLARES_METHOD → account_helpers.pet_system.PetSystem.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.pet_system.PetSystem — DECLARES_METHOD → account_helpers.pet_system.PetSystem.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.pet_system.PetSystem — DECLARES_METHOD → account_helpers.pet_system.PetSystem.selectActiveBonus (Runtime class dictionary)
- account_helpers.pet_system.PetSystem — DECLARES_METHOD → account_helpers.pet_system.PetSystem.selectActivePet (Runtime class dictionary)
- account_helpers.pet_system.PetSystem — DECLARES_METHOD → account_helpers.pet_system.PetSystem.selectPetName (Runtime class dictionary)
- account_helpers.pet_system.PetSystem — DECLARES_METHOD → account_helpers.pet_system.PetSystem.selectPetStateBehavior (Runtime class dictionary)
- account_helpers.pet_system.PetSystem — DECLARES_METHOD → account_helpers.pet_system.PetSystem.synchronize (Runtime class dictionary)
- account_helpers.pet_system.PetSystem — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.pet_system.SYNERGY_POINTS_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.pet_system.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.pet_system — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.pet_system — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:07Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 20 relationships.
