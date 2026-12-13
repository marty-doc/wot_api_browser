# gui.entitlements runtime API

- Module: gui.entitlements
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:22Z
- Symbols: 1
- Resources: 0

## Runtime symbols

### gui.entitlements

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "entitlement_common", 
    "entitlement_model", 
    "entitlements_controller", 
    "entitlements_requester", 
    "tankmen_entitlements_cache"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.entitlements — IMPORTS → gui.entitlements.entitlement_common (Runtime module namespace reference)
- gui.entitlements — IMPORTS → gui.entitlements.entitlement_model (Runtime module namespace reference)
- gui.entitlements — IMPORTS → gui.entitlements.entitlements_controller (Runtime module namespace reference)
- gui.entitlements — IMPORTS → gui.entitlements.entitlements_requester (Runtime module namespace reference)
- gui.entitlements — IMPORTS → gui.entitlements.tankmen_entitlements_cache (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:22Z | runtime_introspection | Read-only REPL inventory: 1 symbols and 5 relationships.
