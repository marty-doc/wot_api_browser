# Options runtime API

- Module: Options
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:08Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### Options

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "getOptionBool", 
    "getOptionFloat", 
    "getOptionInt", 
    "getOptionMatrix34", 
    "getOptionString", 
    "getOptionVector2", 
    "getOptionVector3", 
    "getOptionVector4", 
    "setOption", 
    "setOptionBool", 
    "setOptionFloat", 
    "setOptionInt", 
    "setOptionMatrix34", 
    "setOptionString", 
    "setOptionVector2", 
    "setOptionVector3", 
    "setOptionVector4", 
    "wg_preferencesExistedAtStartup"
  ]
}

### Options.getOptionBool

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getOptionBool(name: unicode, defaultVal: bool = False) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getOptionBool(name: unicode, defaultVal: bool = False) -> bool\n", 
    "kind": "native_callable"
  }
}

### Options.getOptionFloat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getOptionFloat(name: unicode, defaultVal: float = 0.0) -> float


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getOptionFloat(name: unicode, defaultVal: float = 0.0) -> float\n", 
    "kind": "native_callable"
  }
}

### Options.getOptionInt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getOptionInt(name: unicode, defaultVal: int = 0) -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getOptionInt(name: unicode, defaultVal: int = 0) -> int\n", 
    "kind": "native_callable"
  }
}

### Options.getOptionMatrix34

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getOptionMatrix34(name: unicode, defaultVal: Matrix = [     1.0000,     0.0000,     0.0000,     0.0000 ]
[     0.0000,     1.0000,     0.0000,     0.0000 ]
[     0.0000,     0.0000,     1.0000,     0.0000 ]
[     0.0000,     0.0000,     0.0000,     1.0000 ]
) -> Matrix


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getOptionMatrix34(name: unicode, defaultVal: Matrix = [     1.0000,     0.0000,     0.0000,     0.0000 ]\n[     0.0000,     1.0000,     0.0000,     0.0000 ]\n[     0.0000,     0.0000,     1.0000,     0.0000 ]\n[     0.0000,     0.0000,     0.0000,     1.0000 ]\n) -> Matrix\n", 
    "kind": "native_callable"
  }
}

### Options.getOptionString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getOptionString(name: unicode, defaultVal: unicode = u'') -> unicode


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getOptionString(name: unicode, defaultVal: unicode = u'') -> unicode\n", 
    "kind": "native_callable"
  }
}

### Options.getOptionVector2

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getOptionVector2(name: unicode, defaultVal: Vector2 = (0, 0)) -> Vector2


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getOptionVector2(name: unicode, defaultVal: Vector2 = (0, 0)) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### Options.getOptionVector3

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getOptionVector3(name: unicode, defaultVal: Vector3 = (0, 0, 0)) -> Vector3


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getOptionVector3(name: unicode, defaultVal: Vector3 = (0, 0, 0)) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### Options.getOptionVector4

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getOptionVector4(name: unicode, defaultVal: Vector4 = (0, 0, 0, 0)) -> Vector4


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getOptionVector4(name: unicode, defaultVal: Vector4 = (0, 0, 0, 0)) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### Options.setOption

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOption(arg0: unicode, arg1: object) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setOption(arg0: unicode, arg1: object) -> None\n", 
    "kind": "native_callable"
  }
}

### Options.setOptionBool

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOptionBool(arg0: unicode, arg1: bool) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setOptionBool(arg0: unicode, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Options.setOptionFloat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOptionFloat(arg0: unicode, arg1: float) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setOptionFloat(arg0: unicode, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Options.setOptionInt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOptionInt(arg0: unicode, arg1: int) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setOptionInt(arg0: unicode, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### Options.setOptionMatrix34

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOptionMatrix34(arg0: unicode, arg1: Matrix) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setOptionMatrix34(arg0: unicode, arg1: Matrix) -> None\n", 
    "kind": "native_callable"
  }
}

### Options.setOptionString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOptionString(arg0: unicode, arg1: unicode) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setOptionString(arg0: unicode, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### Options.setOptionVector2

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOptionVector2(arg0: unicode, arg1: Vector2) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setOptionVector2(arg0: unicode, arg1: Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### Options.setOptionVector3

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOptionVector3(arg0: unicode, arg1: Vector3) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setOptionVector3(arg0: unicode, arg1: Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### Options.setOptionVector4

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOptionVector4(arg0: unicode, arg1: Vector4) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setOptionVector4(arg0: unicode, arg1: Vector4) -> None\n", 
    "kind": "native_callable"
  }
}

### Options.wg_preferencesExistedAtStartup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

wg_preferencesExistedAtStartup() -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "wg_preferencesExistedAtStartup() -> bool\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:08Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 0 relationships.
