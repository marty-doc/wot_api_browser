# gui.wgcg.promo_screens.parsers runtime API

- Module: gui.wgcg.promo_screens.parsers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:17Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.wgcg.promo_screens.parsers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "PromoDataParser"
  ]
}

### gui.wgcg.promo_screens.parsers.PromoDataParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ALL_FIELDS_MAP", 
    "_BOOL_FIELDS", 
    "_DATA_FIELDS_MAP", 
    "_DATA_FIELD_NAME", 
    "_INT64_FIELDS", 
    "_INT_FIELDS", 
    "_PromoDataParser__abstractParse", 
    "_PromoDataParser__extractFromArray", 
    "_PromoDataParser__extractFromXML", 
    "parse", 
    "parseXML"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.promo_screens.parsers.PromoDataParser._PromoDataParser__abstractParse

- Kind: method
- Signature: (cls, data, extractor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.parsers.PromoDataParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "data", 
      "extractor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/parsers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.parsers.PromoDataParser._PromoDataParser__extractFromArray

- Kind: method
- Signature: (data, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.parsers.PromoDataParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/parsers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.parsers.PromoDataParser._PromoDataParser__extractFromXML

- Kind: method
- Signature: (cls, data, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.parsers.PromoDataParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "data", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/parsers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.parsers.PromoDataParser.parse

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.parsers.PromoDataParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/parsers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.parsers.PromoDataParser.parseXML

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.parsers.PromoDataParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/parsers.py", 
    "first_line": 69, 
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

- gui.wgcg.promo_screens.parsers.PromoDataParser — DECLARES_METHOD → gui.wgcg.promo_screens.parsers.PromoDataParser._PromoDataParser__abstractParse (Runtime class dictionary)
- gui.wgcg.promo_screens.parsers.PromoDataParser — DECLARES_METHOD → gui.wgcg.promo_screens.parsers.PromoDataParser._PromoDataParser__extractFromArray (Runtime class dictionary)
- gui.wgcg.promo_screens.parsers.PromoDataParser — DECLARES_METHOD → gui.wgcg.promo_screens.parsers.PromoDataParser._PromoDataParser__extractFromXML (Runtime class dictionary)
- gui.wgcg.promo_screens.parsers.PromoDataParser — DECLARES_METHOD → gui.wgcg.promo_screens.parsers.PromoDataParser.parse (Runtime class dictionary)
- gui.wgcg.promo_screens.parsers.PromoDataParser — DECLARES_METHOD → gui.wgcg.promo_screens.parsers.PromoDataParser.parseXML (Runtime class dictionary)
- gui.wgcg.promo_screens.parsers.PromoDataParser — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:17Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
