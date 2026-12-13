# items.passports runtime API

- Module: items.passports
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:47Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### items.passports

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "PassportCache", 
    "absolute_import", 
    "acceptOn", 
    "distinctFrom", 
    "invalidFemalePassportProducer", 
    "invalidMalePassportProducer", 
    "maxAttempts", 
    "passport_generator", 
    "typing", 
    "uniformIds"
  ]
}

### items.passports.PassportCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.list"
  ]
}

### items.passports.acceptOn

- Kind: function
- Signature: (key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.passports.distinctFrom

- Kind: function
- Signature: (old=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.passports.invalidFemalePassportProducer

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.passports.invalidMalePassportProducer

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.passports.maxAttempts

- Kind: function
- Signature: (count=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.passports.passport_generator

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.passports.uniformIds

- Kind: function
- Signature: ()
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

- items.passports.PassportCache — INHERITS → __builtin__.list (Runtime class __bases__)
- items.passports — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:47Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 2 relationships.
