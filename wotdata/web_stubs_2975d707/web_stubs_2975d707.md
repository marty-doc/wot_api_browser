# web_stubs runtime API

- Module: web_stubs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:26Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### web_stubs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "i18n"
  ]
}

### web_stubs.i18n

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "makeString"
  ], 
  "bases": []
}

### web_stubs.i18n.makeString

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web_stubs.i18n"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- web_stubs.i18n — DECLARES_METHOD → web_stubs.i18n.makeString (Runtime class dictionary)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:26Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
