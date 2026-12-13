# urlparse runtime API

- Module: urlparse
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:18Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### urlparse

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "MAX_CACHE_SIZE", 
    "ParseResult", 
    "ResultMixin", 
    "SplitResult", 
    "_asciire", 
    "_checknetloc", 
    "_hexdig", 
    "_hextochr", 
    "_is_unicode", 
    "_parse_cache", 
    "_splitnetloc", 
    "_splitparams", 
    "clear_cache", 
    "namedtuple", 
    "non_hierarchical", 
    "parse_qs", 
    "parse_qsl", 
    "re", 
    "scheme_chars", 
    "unquote", 
    "urldefrag", 
    "urljoin", 
    "urlparse", 
    "urlsplit", 
    "urlunparse", 
    "urlunsplit", 
    "uses_fragment", 
    "uses_netloc", 
    "uses_params", 
    "uses_query", 
    "uses_relative"
  ]
}

### urlparse.MAX_CACHE_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### urlparse.ParseResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "geturl"
  ], 
  "bases": [
    "urlparse.ParseResult", 
    "urlparse.ResultMixin"
  ]
}

### urlparse.ParseResult.geturl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urlparse.ParseResult"
}

### urlparse.ResultMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "hostname", 
    "password", 
    "port", 
    "username"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### urlparse.ResultMixin.hostname

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "urlparse.ResultMixin"
}

### urlparse.ResultMixin.password

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "urlparse.ResultMixin"
}

### urlparse.ResultMixin.port

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "urlparse.ResultMixin"
}

### urlparse.ResultMixin.username

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "urlparse.ResultMixin"
}

### urlparse.SplitResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "geturl"
  ], 
  "bases": [
    "urlparse.SplitResult", 
    "urlparse.ResultMixin"
  ]
}

### urlparse.SplitResult.geturl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urlparse.SplitResult"
}

### urlparse._checknetloc

- Kind: function
- Signature: (netloc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### urlparse._hexdig

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### urlparse._is_unicode

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### urlparse._splitnetloc

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### urlparse._splitparams

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### urlparse.clear_cache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### urlparse.namedtuple

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### urlparse.parse_qs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### urlparse.parse_qsl

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### urlparse.scheme_chars

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### urlparse.unquote

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### urlparse.urldefrag

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### urlparse.urljoin

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### urlparse.urlparse

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### urlparse.urlsplit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### urlparse.urlunparse

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### urlparse.urlunsplit

- Kind: function
- Signature: (data)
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

- urlparse.ParseResult — DECLARES_METHOD → urlparse.ParseResult.geturl (Runtime class dictionary)
- urlparse.ParseResult — INHERITS → urlparse.ParseResult (Runtime class __bases__)
- urlparse.ParseResult — INHERITS → urlparse.ResultMixin (Runtime class __bases__)
- urlparse.ResultMixin — DECLARES_PROPERTY → urlparse.ResultMixin.hostname (Runtime property descriptor)
- urlparse.ResultMixin — DECLARES_PROPERTY → urlparse.ResultMixin.password (Runtime property descriptor)
- urlparse.ResultMixin — DECLARES_PROPERTY → urlparse.ResultMixin.port (Runtime property descriptor)
- urlparse.ResultMixin — DECLARES_PROPERTY → urlparse.ResultMixin.username (Runtime property descriptor)
- urlparse.ResultMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- urlparse.SplitResult — DECLARES_METHOD → urlparse.SplitResult.geturl (Runtime class dictionary)
- urlparse.SplitResult — INHERITS → urlparse.ResultMixin (Runtime class __bases__)
- urlparse.SplitResult — INHERITS → urlparse.SplitResult (Runtime class __bases__)
- urlparse — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:18Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 12 relationships.
