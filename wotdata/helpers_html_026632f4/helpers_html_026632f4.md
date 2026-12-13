# helpers.html runtime API

- Module: helpers.html
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:18Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### helpers.html

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "LOG_CURRENT_EXCEPTION", 
    "_getText_re", 
    "_search", 
    "absolute_import", 
    "escape", 
    "i18n", 
    "re", 
    "templates", 
    "translation"
  ]
}

### helpers.html.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.html._search

- Kind: function
- Signature: (match)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.html.escape

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.html.translation

- Kind: function
- Signature: (text)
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

- helpers.html — IMPORTS → helpers.html.templates (Runtime module namespace reference)
- helpers.html — IMPORTS → helpers.i18n (Runtime module namespace reference)
- helpers.html — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:18Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 3 relationships.
