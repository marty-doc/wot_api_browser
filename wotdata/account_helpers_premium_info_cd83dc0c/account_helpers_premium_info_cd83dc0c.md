# account_helpers.premium_info runtime API

- Module: account_helpers.premium_info
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:44Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### account_helpers.premium_info

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "PREMIUM_TYPE", 
    "PremiumInfo", 
    "absolute_import"
  ]
}

### account_helpers.premium_info.PREMIUM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

### account_helpers.premium_info.PREMIUM_TYPE.activePremium

- Kind: method
- Signature: (cls, premMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.premium_info.PREMIUM_TYPE"
}

### account_helpers.premium_info.PREMIUM_TYPE.initialData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.premium_info.PREMIUM_TYPE"
}

### account_helpers.premium_info.PremiumInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "activePremiumExpiryTime", 
    "activePremiumType", 
    "data", 
    "isActivePremium", 
    "isPremium", 
    "totalPremiumExpiryTime", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.premium_info.PremiumInfo.activePremiumExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.premium_info.PremiumInfo"
}

### account_helpers.premium_info.PremiumInfo.activePremiumType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.premium_info.PremiumInfo"
}

### account_helpers.premium_info.PremiumInfo.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.premium_info.PremiumInfo"
}

### account_helpers.premium_info.PremiumInfo.isActivePremium

- Kind: method
- Signature: (self, checkPremiumType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.premium_info.PremiumInfo"
}

### account_helpers.premium_info.PremiumInfo.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.premium_info.PremiumInfo"
}

### account_helpers.premium_info.PremiumInfo.totalPremiumExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.premium_info.PremiumInfo"
}

### account_helpers.premium_info.PremiumInfo.update

- Kind: method
- Signature: (self, rawPremiumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.premium_info.PremiumInfo"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.premium_info.PREMIUM_TYPE — DECLARES_METHOD → account_helpers.premium_info.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- account_helpers.premium_info.PREMIUM_TYPE — DECLARES_METHOD → account_helpers.premium_info.PREMIUM_TYPE.initialData (Runtime class dictionary)
- account_helpers.premium_info.PremiumInfo — DECLARES_METHOD → account_helpers.premium_info.PremiumInfo.isActivePremium (Runtime class dictionary)
- account_helpers.premium_info.PremiumInfo — DECLARES_METHOD → account_helpers.premium_info.PremiumInfo.update (Runtime class dictionary)
- account_helpers.premium_info.PremiumInfo — DECLARES_PROPERTY → account_helpers.premium_info.PremiumInfo.activePremiumExpiryTime (Runtime property descriptor)
- account_helpers.premium_info.PremiumInfo — DECLARES_PROPERTY → account_helpers.premium_info.PremiumInfo.activePremiumType (Runtime property descriptor)
- account_helpers.premium_info.PremiumInfo — DECLARES_PROPERTY → account_helpers.premium_info.PremiumInfo.data (Runtime property descriptor)
- account_helpers.premium_info.PremiumInfo — DECLARES_PROPERTY → account_helpers.premium_info.PremiumInfo.isPremium (Runtime property descriptor)
- account_helpers.premium_info.PremiumInfo — DECLARES_PROPERTY → account_helpers.premium_info.PremiumInfo.totalPremiumExpiryTime (Runtime property descriptor)
- account_helpers.premium_info.PremiumInfo — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:07Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 10 relationships.
