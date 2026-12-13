# future.moves.urllib.response runtime API

- Module: future.moves.urllib.response
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:20Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### future.moves.urllib.response

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "PY3", 
    "addbase", 
    "addclosehook", 
    "addinfo", 
    "addinfourl", 
    "standard_library"
  ]
}

### future.moves.urllib.response.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.moves.urllib.response.addbase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "close"
  ], 
  "bases": []
}

### future.moves.urllib.response.addbase.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.response.addbase"
}

### future.moves.urllib.response.addclosehook

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "close"
  ], 
  "bases": [
    "urllib.addbase"
  ]
}

### future.moves.urllib.response.addclosehook.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.response.addclosehook"
}

### future.moves.urllib.response.addinfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "info"
  ], 
  "bases": [
    "urllib.addbase"
  ]
}

### future.moves.urllib.response.addinfo.info

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.response.addinfo"
}

### future.moves.urllib.response.addinfourl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getcode", 
    "geturl", 
    "info"
  ], 
  "bases": [
    "urllib.addbase"
  ]
}

### future.moves.urllib.response.addinfourl.getcode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.response.addinfourl"
}

### future.moves.urllib.response.addinfourl.geturl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.response.addinfourl"
}

### future.moves.urllib.response.addinfourl.info

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.response.addinfourl"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- future.moves.urllib.response.addbase — DECLARES_METHOD → future.moves.urllib.response.addbase.close (Runtime class dictionary)
- future.moves.urllib.response.addclosehook — DECLARES_METHOD → future.moves.urllib.response.addclosehook.close (Runtime class dictionary)
- future.moves.urllib.response.addclosehook — INHERITS → urllib.addbase (Runtime class __bases__)
- future.moves.urllib.response.addinfourl — DECLARES_METHOD → future.moves.urllib.response.addinfourl.getcode (Runtime class dictionary)
- future.moves.urllib.response.addinfourl — DECLARES_METHOD → future.moves.urllib.response.addinfourl.geturl (Runtime class dictionary)
- future.moves.urllib.response.addinfourl — DECLARES_METHOD → future.moves.urllib.response.addinfourl.info (Runtime class dictionary)
- future.moves.urllib.response.addinfourl — INHERITS → urllib.addbase (Runtime class __bases__)
- future.moves.urllib.response.addinfo — DECLARES_METHOD → future.moves.urllib.response.addinfo.info (Runtime class dictionary)
- future.moves.urllib.response.addinfo — INHERITS → urllib.addbase (Runtime class __bases__)
- future.moves.urllib.response — IMPORTS → future.standard_library (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:40Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 10 relationships.
