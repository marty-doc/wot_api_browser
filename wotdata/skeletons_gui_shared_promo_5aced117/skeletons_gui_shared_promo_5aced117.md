# skeletons.gui.shared.promo runtime API

- Module: skeletons.gui.shared.promo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:31Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### skeletons.gui.shared.promo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "IPromoLogger"
  ]
}

### skeletons.gui.shared.promo.IPromoLogger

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

### skeletons.gui.shared.promo.IPromoLogger.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.promo.IPromoLogger", 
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

### skeletons.gui.shared.promo.IPromoLogger.getLoggingFuture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.promo.IPromoLogger", 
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

### skeletons.gui.shared.promo.IPromoLogger.logAction

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.promo.IPromoLogger", 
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

### skeletons.gui.shared.promo.IPromoLogger.logTeaserAction

- Kind: method
- Signature: (self, teaserData, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.promo.IPromoLogger", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.shared.promo.IPromoLogger — DECLARES_METHOD → skeletons.gui.shared.promo.IPromoLogger.fini (Runtime class dictionary)
- skeletons.gui.shared.promo.IPromoLogger — DECLARES_METHOD → skeletons.gui.shared.promo.IPromoLogger.getLoggingFuture (Runtime class dictionary)
- skeletons.gui.shared.promo.IPromoLogger — DECLARES_METHOD → skeletons.gui.shared.promo.IPromoLogger.logAction (Runtime class dictionary)
- skeletons.gui.shared.promo.IPromoLogger — DECLARES_METHOD → skeletons.gui.shared.promo.IPromoLogger.logTeaserAction (Runtime class dictionary)
- skeletons.gui.shared.promo.IPromoLogger — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:31Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
