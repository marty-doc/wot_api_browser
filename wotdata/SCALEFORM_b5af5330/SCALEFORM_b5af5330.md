# SCALEFORM runtime API

- Module: SCALEFORM
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:04Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### SCALEFORM

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "EXACT_FIT", 
    "MemoryIntegrityCheck", 
    "MemoryReport", 
    "MemoryUltimateCheck", 
    "NO_BORDER", 
    "NO_SCALE", 
    "PurgeCache", 
    "SHOW_ALL", 
    "eMovieScaleMode", 
    "getWebTextureUrl", 
    "hasScaleformWebRender", 
    "resetScaleformWebRender", 
    "setScaleformWebRender"
  ]
}

### SCALEFORM.MemoryIntegrityCheck

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

MemoryIntegrityCheck() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "MemoryIntegrityCheck() -> None\n", 
    "kind": "native_callable"
  }
}

### SCALEFORM.MemoryReport

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

MemoryReport(type: int, xmlFormat: bool = False) -> unicode


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "MemoryReport(type: int, xmlFormat: bool = False) -> unicode\n", 
    "kind": "native_callable"
  }
}

### SCALEFORM.MemoryUltimateCheck

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

MemoryUltimateCheck() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "MemoryUltimateCheck() -> None\n", 
    "kind": "native_callable"
  }
}

### SCALEFORM.PurgeCache

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

PurgeCache(*args, **kwargs)
Overloaded function.

1. PurgeCache() -> None

2. PurgeCache() -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "PurgeCache(*args, **kwargs)\nOverloaded function.\n\n1. PurgeCache() -> None\n\n2. PurgeCache() -> bool\n", 
    "kind": "native_callable"
  }
}

### SCALEFORM.eMovieScaleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  EXACT_FIT

  SHOW_ALL

  NO_BORDER

  NO_SCALE

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "EXACT_FIT", 
    "NO_BORDER", 
    "NO_SCALE", 
    "SHOW_ALL", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### SCALEFORM.eMovieScaleMode.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SCALEFORM.eMovieScaleMode"
}

### SCALEFORM.getWebTextureUrl

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getWebTextureUrl(browserId: int) -> unicode


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getWebTextureUrl(browserId: int) -> unicode\n", 
    "kind": "native_callable"
  }
}

### SCALEFORM.hasScaleformWebRender

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

hasScaleformWebRender(browserId: int) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "hasScaleformWebRender(browserId: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### SCALEFORM.resetScaleformWebRender

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

resetScaleformWebRender(browserId: int) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "resetScaleformWebRender(browserId: int) -> None\n", 
    "kind": "native_callable"
  }
}

### SCALEFORM.setScaleformWebRender

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setScaleformWebRender(browserId: int) -> unicode


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setScaleformWebRender(browserId: int) -> unicode\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- SCALEFORM.eMovieScaleMode — DECLARES_PROPERTY → SCALEFORM.eMovieScaleMode.name (Runtime property descriptor)
- SCALEFORM.eMovieScaleMode — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:04Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 2 relationships.
