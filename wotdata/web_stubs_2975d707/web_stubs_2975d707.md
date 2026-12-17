# web_stubs runtime API

- Module: web_stubs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:52Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### web_stubs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "i18n"
  ]
}

### web_stubs.i18n

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "web_stubs.i18n", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/web_stubs.py", 
    "first_line": 3, 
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

- web_stubs.i18n — DECLARES_METHOD → web_stubs.i18n.makeString (Runtime class dictionary)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:52Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
