# gui.veh_post_progression.formatters.ext_currency runtime API

- Module: gui.veh_post_progression.formatters.ext_currency
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:56Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.veh_post_progression.formatters.ext_currency

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ExtendedCurrency", 
    "_EXTENDED_CURRENCY_TO_BW_FORMATTER", 
    "_EXTENDED_CURRENCY_TO_TEXT_STYLE", 
    "backport", 
    "formatExtendedCurrencyValue", 
    "getBWFormatter", 
    "getStyle", 
    "text_styles"
  ]
}

### gui.veh_post_progression.formatters.ext_currency.ExtendedCurrency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BY_WEIGHT", 
    "FREE_XP", 
    "VEH_XP", 
    "XP"
  ], 
  "bases": [
    "gui.shared.money.Currency"
  ]
}

### gui.veh_post_progression.formatters.ext_currency.formatExtendedCurrencyValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.formatters.ext_currency.getBWFormatter

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.formatters.ext_currency.getStyle

- Kind: function
- Signature: (currency)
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

- gui.veh_post_progression.formatters.ext_currency.ExtendedCurrency — INHERITS → gui.shared.money.Currency (Runtime class __bases__)
- gui.veh_post_progression.formatters.ext_currency — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.veh_post_progression.formatters.ext_currency — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:56Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 3 relationships.
