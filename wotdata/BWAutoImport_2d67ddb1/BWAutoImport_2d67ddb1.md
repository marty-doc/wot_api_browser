# BWAutoImport runtime API

- Module: BWAutoImport
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:20Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### BWAutoImport

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "WeakMethodProxy", 
    "_fix_base_handler_in_urllib2", 
    "_fix_http_response_in_urllib2", 
    "_fix_namedtuple", 
    "_fix_ordered_dict", 
    "_fix_proxy_handler_in_urllib2", 
    "_fixed_asdict", 
    "_proxy", 
    "absolute_import", 
    "collections", 
    "inspect"
  ]
}

### BWAutoImport.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### BWAutoImport._fix_base_handler_in_urllib2

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWAutoImport._fix_http_response_in_urllib2

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWAutoImport._fix_namedtuple

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWAutoImport._fix_ordered_dict

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWAutoImport._fix_proxy_handler_in_urllib2

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWAutoImport._fixed_asdict

- Kind: function
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWAutoImport._proxy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

proxy(object[, callback]) -- create a proxy object that weakly
references 'object'.  'callback', if given, is called with a
reference to the proxy when 'object' is about to be finalized.

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- BWAutoImport.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- BWAutoImport — IMPORTS → collections (Runtime module namespace reference)
- BWAutoImport — IMPORTS → inspect (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:20Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 3 relationships.
