# ContactInfo runtime API

- Module: ContactInfo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:57Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### ContactInfo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ContactInfo", 
    "Settings", 
    "absolute_import"
  ]
}

### ContactInfo.ContactInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "KEY_EMAIL", 
    "KEY_HOST", 
    "KEY_PASSWORD", 
    "KEY_REMEMBER", 
    "KEY_USER", 
    "_ContactInfo__checkLoginDataSection", 
    "getLoginDataSection", 
    "readLocalLoginData", 
    "writeLocalLoginData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ContactInfo.ContactInfo._ContactInfo__checkLoginDataSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ContactInfo.ContactInfo"
}

### ContactInfo.ContactInfo.getLoginDataSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ContactInfo.ContactInfo"
}

### ContactInfo.ContactInfo.readLocalLoginData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ContactInfo.ContactInfo"
}

### ContactInfo.ContactInfo.writeLocalLoginData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ContactInfo.ContactInfo"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ContactInfo.ContactInfo — DECLARES_METHOD → ContactInfo.ContactInfo._ContactInfo__checkLoginDataSection (Runtime class dictionary)
- ContactInfo.ContactInfo — DECLARES_METHOD → ContactInfo.ContactInfo.getLoginDataSection (Runtime class dictionary)
- ContactInfo.ContactInfo — DECLARES_METHOD → ContactInfo.ContactInfo.readLocalLoginData (Runtime class dictionary)
- ContactInfo.ContactInfo — DECLARES_METHOD → ContactInfo.ContactInfo.writeLocalLoginData (Runtime class dictionary)
- ContactInfo.ContactInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- ContactInfo — IMPORTS → Settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:57Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
