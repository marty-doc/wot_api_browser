# helpers.http.url_formatters runtime API

- Module: helpers.http.url_formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:34Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### helpers.http.url_formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "URL_PARTS_IDS", 
    "absolute_import", 
    "addParamsToUrlQuery", 
    "parse", 
    "separateQuery", 
    "typing"
  ]
}

### helpers.http.url_formatters.URL_PARTS_IDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FRAGMENT", 
    "NETLOC", 
    "PARAMS", 
    "PATH", 
    "QUERY", 
    "SCHEME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.http.url_formatters.addParamsToUrlQuery

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "url", 
      "params", 
      "keepBlankValues"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/helpers/http/url_formatters.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.url_formatters.separateQuery

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/url_formatters.py", 
    "first_line": 32, 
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

- helpers.http.url_formatters.URL_PARTS_IDS — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.http.url_formatters — IMPORTS → future.moves.urllib.parse (Runtime module namespace reference)
- helpers.http.url_formatters — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:34Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
