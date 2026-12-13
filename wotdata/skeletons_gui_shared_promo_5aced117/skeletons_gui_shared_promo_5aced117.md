# skeletons.gui.shared.promo runtime API

- Module: skeletons.gui.shared.promo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:05Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### skeletons.gui.shared.promo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IPromoLogger"
  ]
}

### skeletons.gui.shared.promo.IPromoLogger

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

### skeletons.gui.shared.promo.IPromoLogger.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.promo.IPromoLogger"
}

### skeletons.gui.shared.promo.IPromoLogger.getLoggingFuture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.promo.IPromoLogger"
}

### skeletons.gui.shared.promo.IPromoLogger.logAction

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.promo.IPromoLogger"
}

### skeletons.gui.shared.promo.IPromoLogger.logTeaserAction

- Kind: method
- Signature: (self, teaserData, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.promo.IPromoLogger"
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

- 2026-12-13T12:36:05Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
