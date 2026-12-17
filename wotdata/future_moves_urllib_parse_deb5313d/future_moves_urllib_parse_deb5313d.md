# future.moves.urllib.parse runtime API

- Module: future.moves.urllib.parse
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:35Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### future.moves.urllib.parse

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "PY3", 
    "ParseResult", 
    "SplitResult", 
    "absolute_import", 
    "parse_qs", 
    "parse_qsl", 
    "quote", 
    "quote_plus", 
    "splitquery", 
    "suspend_hooks", 
    "unquote", 
    "unquote_plus", 
    "urldefrag", 
    "urlencode", 
    "urljoin", 
    "urlparse", 
    "urlsplit", 
    "urlunparse", 
    "urlunsplit"
  ]
}

### future.moves.urllib.parse.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.moves.urllib.parse.ParseResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "geturl"
  ], 
  "bases": [
    "urlparse.ParseResult", 
    "urlparse.ResultMixin"
  ]
}

### future.moves.urllib.parse.ParseResult.geturl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.parse.ParseResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urlparse.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.parse.SplitResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "geturl"
  ], 
  "bases": [
    "urlparse.SplitResult", 
    "urlparse.ResultMixin"
  ]
}

### future.moves.urllib.parse.SplitResult.geturl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.parse.SplitResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urlparse.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.parse.parse_qs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "qs", 
      "keep_blank_values", 
      "strict_parsing", 
      "max_num_fields"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0", 
      ""
    ], 
    "filename": "scripts/common/Lib/urlparse.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.parse.parse_qsl

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "qs", 
      "keep_blank_values", 
      "strict_parsing", 
      "max_num_fields"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0", 
      ""
    ], 
    "filename": "scripts/common/Lib/urlparse.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.parse.quote

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "safe"
    ], 
    "code_flags": 67, 
    "defaults": [
      "/"
    ], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.parse.quote_plus

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "safe"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.parse.splitquery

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.parse.suspend_hooks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.urllib.parse.unquote

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.parse.unquote_plus

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.parse.urldefrag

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urlparse.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.parse.urlencode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "query", 
      "doseq"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.parse.urljoin

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "base", 
      "url", 
      "allow_fragments"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/Lib/urlparse.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.parse.urlparse

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "url", 
      "scheme", 
      "allow_fragments"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/common/Lib/urlparse.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.parse.urlsplit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "url", 
      "scheme", 
      "allow_fragments"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/common/Lib/urlparse.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.parse.urlunparse

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urlparse.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.parse.urlunsplit

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urlparse.py", 
    "first_line": 254, 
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

- future.moves.urllib.parse.ParseResult — DECLARES_METHOD → future.moves.urllib.parse.ParseResult.geturl (Runtime class dictionary)
- future.moves.urllib.parse.ParseResult — INHERITS → urlparse.ParseResult (Runtime class __bases__)
- future.moves.urllib.parse.ParseResult — INHERITS → urlparse.ResultMixin (Runtime class __bases__)
- future.moves.urllib.parse.SplitResult — DECLARES_METHOD → future.moves.urllib.parse.SplitResult.geturl (Runtime class dictionary)
- future.moves.urllib.parse.SplitResult — INHERITS → urlparse.ResultMixin (Runtime class __bases__)
- future.moves.urllib.parse.SplitResult — INHERITS → urlparse.SplitResult (Runtime class __bases__)
- future.moves.urllib.parse.suspend_hooks — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:35Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 7 relationships.
