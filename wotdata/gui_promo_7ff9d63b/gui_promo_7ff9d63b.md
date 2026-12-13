# gui.promo runtime API

- Module: gui.promo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:07Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.promo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 8, 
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
  "owner_class": "gui.promo.IPromoLogger"
}

### gui.promo.IPromoLogger.getLoggingFuture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.IPromoLogger"
}

### gui.promo.IPromoLogger.logAction

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.IPromoLogger"
}

### gui.promo.IPromoLogger.logTeaserAction

- Kind: method
- Signature: (self, teaserData, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.IPromoLogger"
}

### gui.promo.getPromoConfig

- Kind: function
- Signature: (manager)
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

- gui.promo.IPromoLogger — DECLARES_METHOD → gui.promo.IPromoLogger.fini (Runtime class dictionary)
- gui.promo.IPromoLogger — DECLARES_METHOD → gui.promo.IPromoLogger.getLoggingFuture (Runtime class dictionary)
- gui.promo.IPromoLogger — DECLARES_METHOD → gui.promo.IPromoLogger.logAction (Runtime class dictionary)
- gui.promo.IPromoLogger — DECLARES_METHOD → gui.promo.IPromoLogger.logTeaserAction (Runtime class dictionary)
- gui.promo.IPromoLogger — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.promo — IMPORTS → gui.promo.constants (Runtime module namespace reference)
- gui.promo — IMPORTS → gui.promo.promo_logger (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:07Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.
