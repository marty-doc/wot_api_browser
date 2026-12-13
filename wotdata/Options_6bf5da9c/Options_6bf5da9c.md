# Options runtime API

- Module: Options
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:09Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### Options

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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
  "callable": true
}

### Options.getOptionFloat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getOptionFloat(name: unicode, defaultVal: float = 0.0) -> float


Attributes JSON:
{
  "callable": true
}

### Options.getOptionInt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getOptionInt(name: unicode, defaultVal: int = 0) -> int


Attributes JSON:
{
  "callable": true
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
  "callable": true
}

### Options.getOptionString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getOptionString(name: unicode, defaultVal: unicode = u'') -> unicode


Attributes JSON:
{
  "callable": true
}

### Options.getOptionVector2

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getOptionVector2(name: unicode, defaultVal: Vector2 = (0, 0)) -> Vector2


Attributes JSON:
{
  "callable": true
}

### Options.getOptionVector3

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getOptionVector3(name: unicode, defaultVal: Vector3 = (0, 0, 0)) -> Vector3


Attributes JSON:
{
  "callable": true
}

### Options.getOptionVector4

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getOptionVector4(name: unicode, defaultVal: Vector4 = (0, 0, 0, 0)) -> Vector4


Attributes JSON:
{
  "callable": true
}

### Options.setOption

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOption(arg0: unicode, arg1: object) -> None


Attributes JSON:
{
  "callable": true
}

### Options.setOptionBool

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOptionBool(arg0: unicode, arg1: bool) -> None


Attributes JSON:
{
  "callable": true
}

### Options.setOptionFloat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOptionFloat(arg0: unicode, arg1: float) -> None


Attributes JSON:
{
  "callable": true
}

### Options.setOptionInt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOptionInt(arg0: unicode, arg1: int) -> None


Attributes JSON:
{
  "callable": true
}

### Options.setOptionMatrix34

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOptionMatrix34(arg0: unicode, arg1: Matrix) -> None


Attributes JSON:
{
  "callable": true
}

### Options.setOptionString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOptionString(arg0: unicode, arg1: unicode) -> None


Attributes JSON:
{
  "callable": true
}

### Options.setOptionVector2

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOptionVector2(arg0: unicode, arg1: Vector2) -> None


Attributes JSON:
{
  "callable": true
}

### Options.setOptionVector3

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOptionVector3(arg0: unicode, arg1: Vector3) -> None


Attributes JSON:
{
  "callable": true
}

### Options.setOptionVector4

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setOptionVector4(arg0: unicode, arg1: Vector4) -> None


Attributes JSON:
{
  "callable": true
}

### Options.wg_preferencesExistedAtStartup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

wg_preferencesExistedAtStartup() -> bool


Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:09Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 0 relationships.
