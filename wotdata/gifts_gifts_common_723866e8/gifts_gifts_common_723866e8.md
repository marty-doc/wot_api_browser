# gifts.gifts_common runtime API

- Module: gifts.gifts_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:47Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gifts.gifts_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ClientReqStrategy", 
    "Gift", 
    "GiftEventID", 
    "GiftEventState", 
    "GiftStatus", 
    "IS_DEVELOPMENT", 
    "SoftException", 
    "UNKNOWN_SENDER_ID", 
    "UNPROCESSED_GIFT_DB_ID", 
    "absolute_import"
  ]
}

### gifts.gifts_common.ClientReqStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "AUTO", 
    "DEMAND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gifts.gifts_common.Gift

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_giftID", 
    "_giftItemID", 
    "_meta", 
    "_senderID", 
    "_status", 
    "giftID", 
    "giftItemID", 
    "status", 
    "toOpenExtra"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gifts.gifts_common.Gift.giftID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gifts.gifts_common.Gift"
}

### gifts.gifts_common.Gift.giftItemID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gifts.gifts_common.Gift"
}

### gifts.gifts_common.Gift.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gifts.gifts_common.Gift"
}

### gifts.gifts_common.Gift.toOpenExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gifts.gifts_common.Gift", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/gifts/gifts_common.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gifts.gifts_common.GiftEventID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "DEV_TEST", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gifts.gifts_common.GiftEventState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "DISABLED", 
    "ENABLED", 
    "SUSPENDED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gifts.gifts_common.GiftStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "AVAILABLE", 
    "NEW", 
    "OPENED", 
    "TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gifts.gifts_common.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gifts.gifts_common.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gifts.gifts_common.UNKNOWN_SENDER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gifts.gifts_common.UNPROCESSED_GIFT_DB_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gifts.gifts_common.ClientReqStrategy — INHERITS → __builtin__.object (Runtime class __bases__)
- gifts.gifts_common.GiftEventID — INHERITS → __builtin__.object (Runtime class __bases__)
- gifts.gifts_common.GiftEventState — INHERITS → __builtin__.object (Runtime class __bases__)
- gifts.gifts_common.GiftStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- gifts.gifts_common.Gift — DECLARES_METHOD → gifts.gifts_common.Gift.toOpenExtra (Runtime class dictionary)
- gifts.gifts_common.Gift — DECLARES_PROPERTY → gifts.gifts_common.Gift.giftID (Runtime property descriptor)
- gifts.gifts_common.Gift — DECLARES_PROPERTY → gifts.gifts_common.Gift.giftItemID (Runtime property descriptor)
- gifts.gifts_common.Gift — DECLARES_PROPERTY → gifts.gifts_common.Gift.status (Runtime property descriptor)
- gifts.gifts_common.Gift — INHERITS → __builtin__.object (Runtime class __bases__)
- gifts.gifts_common.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:47Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 10 relationships.
