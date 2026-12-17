# emission_params runtime API

- Module: emission_params
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:26Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### emission_params

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "EmissionParams", 
    "absolute_import", 
    "getEmissionParams", 
    "namedtuple"
  ]
}

### emission_params.EmissionParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

EmissionParams(emissionTexture, emissionDeferredPower, emissionForwardPower)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "emissionDeferredPower", 
    "emissionForwardPower", 
    "emissionTexture"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### emission_params.EmissionParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "emission_params.EmissionParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### emission_params.EmissionParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new EmissionParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "emission_params.EmissionParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### emission_params.EmissionParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new EmissionParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "emission_params.EmissionParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### emission_params.EmissionParams.emissionDeferredPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "emission_params.EmissionParams"
}

### emission_params.EmissionParams.emissionForwardPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "emission_params.EmissionParams"
}

### emission_params.EmissionParams.emissionTexture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "emission_params.EmissionParams"
}

### emission_params.getEmissionParams

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/emission_params.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### emission_params.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- emission_params.EmissionParams — DECLARES_METHOD → emission_params.EmissionParams._asdict (Runtime class dictionary)
- emission_params.EmissionParams — DECLARES_METHOD → emission_params.EmissionParams._make (Runtime class dictionary)
- emission_params.EmissionParams — DECLARES_METHOD → emission_params.EmissionParams._replace (Runtime class dictionary)
- emission_params.EmissionParams — DECLARES_PROPERTY → emission_params.EmissionParams.emissionDeferredPower (Runtime property descriptor)
- emission_params.EmissionParams — DECLARES_PROPERTY → emission_params.EmissionParams.emissionForwardPower (Runtime property descriptor)
- emission_params.EmissionParams — DECLARES_PROPERTY → emission_params.EmissionParams.emissionTexture (Runtime property descriptor)
- emission_params.EmissionParams — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:26Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 7 relationships.
