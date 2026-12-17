# gui.promo runtime API

- Module: gui.promo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:14Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.promo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IPromoLogger", 
    "constants", 
    "getPromoConfig", 
    "promo_logger"
  ]
}

### gui.promo.IPromoLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fini", 
    "getLoggingFuture", 
    "logAction", 
    "logTeaserAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.promo.IPromoLogger.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.IPromoLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/promo.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.promo.IPromoLogger.getLoggingFuture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.IPromoLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teaserData"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/promo.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.promo.IPromoLogger.logAction

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.IPromoLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/promo.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.promo.IPromoLogger.logTeaserAction

- Kind: method
- Signature: (self, teaserData, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.IPromoLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teaserData"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/promo.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.promo.getPromoConfig

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "manager"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/promo/__init__.py", 
    "first_line": 8, 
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

- gui.promo.IPromoLogger — DECLARES_METHOD → gui.promo.IPromoLogger.fini (Runtime class dictionary)
- gui.promo.IPromoLogger — DECLARES_METHOD → gui.promo.IPromoLogger.getLoggingFuture (Runtime class dictionary)
- gui.promo.IPromoLogger — DECLARES_METHOD → gui.promo.IPromoLogger.logAction (Runtime class dictionary)
- gui.promo.IPromoLogger — DECLARES_METHOD → gui.promo.IPromoLogger.logTeaserAction (Runtime class dictionary)
- gui.promo.IPromoLogger — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.promo — IMPORTS → gui.promo.constants (Runtime module namespace reference)
- gui.promo — IMPORTS → gui.promo.promo_logger (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:14Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.
