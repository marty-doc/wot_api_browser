# OpenAutomateWrapper runtime API

- Module: OpenAutomateWrapper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:07Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### OpenAutomateWrapper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "CMD_AUTO_DETECT", 
    "CMD_EXIT", 
    "CMD_GET_ALL_OPTIONS", 
    "CMD_GET_BENCHMARKS", 
    "CMD_GET_CURRENT_OPTIONS", 
    "CMD_RESTART", 
    "CMD_RUN", 
    "CMD_RUN_BENCHMARK", 
    "CMD_SET_OPTIONS", 
    "COMP_OP_EQUAL", 
    "COMP_OP_GREATER", 
    "COMP_OP_GREATER_OR_EQUAL", 
    "COMP_OP_INVALID", 
    "COMP_OP_LESS", 
    "COMP_OP_LESS_OR_EQUAL", 
    "COMP_OP_NOT_EQUAL", 
    "CreateOACommandWrapper", 
    "CreateOANamedOptionWrapper", 
    "CreateOAVersionStructWrapper", 
    "OACommandType", 
    "TYPE_BOOL", 
    "TYPE_ENUM", 
    "TYPE_FLOAT", 
    "TYPE_INT", 
    "TYPE_INVALID", 
    "TYPE_STRING", 
    "bwOAAddBenchmark", 
    "bwOAAddOption", 
    "bwOAAddOptionValue", 
    "bwOAAddResultValue", 
    "bwOAEndBenchmark", 
    "bwOAGetNextCommand", 
    "bwOAInit", 
    "bwOAPrepareForQuit", 
    "bwOARegisterApp", 
    "bwOAStartBenchmark", 
    "eOAComparisonOpType", 
    "eOAOptionDataType", 
    "getOpenAutomateArgument", 
    "getOpenAutomateTestArgument"
  ]
}

### OpenAutomateWrapper.CreateOACommandWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "benchmark"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### OpenAutomateWrapper.CreateOACommandWrapper.benchmark

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OpenAutomateWrapper.CreateOACommandWrapper"
}

### OpenAutomateWrapper.CreateOANamedOptionWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "comparisonOp", 
    "dataType", 
    "enumValue", 
    "maxValueFloat", 
    "maxValueInt", 
    "minValueFloat", 
    "minValueInt", 
    "name", 
    "numSteps", 
    "parentName", 
    "setComparison"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### OpenAutomateWrapper.CreateOANamedOptionWrapper.comparisonOp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "OpenAutomateWrapper.CreateOANamedOptionWrapper"
}

### OpenAutomateWrapper.CreateOANamedOptionWrapper.dataType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "OpenAutomateWrapper.CreateOANamedOptionWrapper"
}

### OpenAutomateWrapper.CreateOANamedOptionWrapper.enumValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "OpenAutomateWrapper.CreateOANamedOptionWrapper"
}

### OpenAutomateWrapper.CreateOANamedOptionWrapper.maxValueFloat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "OpenAutomateWrapper.CreateOANamedOptionWrapper"
}

### OpenAutomateWrapper.CreateOANamedOptionWrapper.maxValueInt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "OpenAutomateWrapper.CreateOANamedOptionWrapper"
}

### OpenAutomateWrapper.CreateOANamedOptionWrapper.minValueFloat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "OpenAutomateWrapper.CreateOANamedOptionWrapper"
}

### OpenAutomateWrapper.CreateOANamedOptionWrapper.minValueInt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "OpenAutomateWrapper.CreateOANamedOptionWrapper"
}

### OpenAutomateWrapper.CreateOANamedOptionWrapper.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "OpenAutomateWrapper.CreateOANamedOptionWrapper"
}

### OpenAutomateWrapper.CreateOANamedOptionWrapper.numSteps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "OpenAutomateWrapper.CreateOANamedOptionWrapper"
}

### OpenAutomateWrapper.CreateOANamedOptionWrapper.parentName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "OpenAutomateWrapper.CreateOANamedOptionWrapper"
}

### OpenAutomateWrapper.CreateOANamedOptionWrapper.setComparison

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setComparison(self: OpenAutomateWrapper.CreateOANamedOptionWrapper, arg0: OpenAutomateWrapper.eOAOptionDataType, arg1: Union[unicode, float, int, bool, int]) -> None


Attributes JSON:
{
  "owner_class": "OpenAutomateWrapper.CreateOANamedOptionWrapper", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setComparison(self: OpenAutomateWrapper.CreateOANamedOptionWrapper, arg0: OpenAutomateWrapper.eOAOptionDataType, arg1: Union[unicode, float, int, bool, int]) -> None\n", 
    "kind": "native_callable"
  }
}

### OpenAutomateWrapper.CreateOAVersionStructWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "build", 
    "custom", 
    "major", 
    "minor"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### OpenAutomateWrapper.CreateOAVersionStructWrapper.build

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "OpenAutomateWrapper.CreateOAVersionStructWrapper"
}

### OpenAutomateWrapper.CreateOAVersionStructWrapper.custom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "OpenAutomateWrapper.CreateOAVersionStructWrapper"
}

### OpenAutomateWrapper.CreateOAVersionStructWrapper.major

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "OpenAutomateWrapper.CreateOAVersionStructWrapper"
}

### OpenAutomateWrapper.CreateOAVersionStructWrapper.minor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "OpenAutomateWrapper.CreateOAVersionStructWrapper"
}

### OpenAutomateWrapper.OACommandType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  CMD_SET_OPTIONS

  CMD_RUN_BENCHMARK

  CMD_GET_CURRENT_OPTIONS

  CMD_GET_BENCHMARKS

  CMD_GET_ALL_OPTIONS

  CMD_EXIT

  CMD_RUN

  CMD_AUTO_DETECT

  CMD_RESTART

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CMD_AUTO_DETECT", 
    "CMD_EXIT", 
    "CMD_GET_ALL_OPTIONS", 
    "CMD_GET_BENCHMARKS", 
    "CMD_GET_CURRENT_OPTIONS", 
    "CMD_RESTART", 
    "CMD_RUN", 
    "CMD_RUN_BENCHMARK", 
    "CMD_SET_OPTIONS", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### OpenAutomateWrapper.OACommandType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OpenAutomateWrapper.OACommandType"
}

### OpenAutomateWrapper.bwOAAddBenchmark

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

bwOAAddBenchmark(arg0: unicode) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "bwOAAddBenchmark(arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### OpenAutomateWrapper.bwOAAddOption

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

bwOAAddOption(arg0: OpenAutomateWrapper.CreateOANamedOptionWrapper) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "bwOAAddOption(arg0: OpenAutomateWrapper.CreateOANamedOptionWrapper) -> None\n", 
    "kind": "native_callable"
  }
}

### OpenAutomateWrapper.bwOAAddOptionValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

bwOAAddOptionValue(arg0: unicode, arg1: OpenAutomateWrapper.eOAOptionDataType, arg2: object) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "bwOAAddOptionValue(arg0: unicode, arg1: OpenAutomateWrapper.eOAOptionDataType, arg2: object) -> None\n", 
    "kind": "native_callable"
  }
}

### OpenAutomateWrapper.bwOAAddResultValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

bwOAAddResultValue(arg0: unicode, arg1: float) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "bwOAAddResultValue(arg0: unicode, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### OpenAutomateWrapper.bwOAEndBenchmark

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

bwOAEndBenchmark() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "bwOAEndBenchmark() -> None\n", 
    "kind": "native_callable"
  }
}

### OpenAutomateWrapper.bwOAGetNextCommand

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

bwOAGetNextCommand(arg0: OpenAutomateWrapper.CreateOACommandWrapper) -> OpenAutomateWrapper.OACommandType


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "bwOAGetNextCommand(arg0: OpenAutomateWrapper.CreateOACommandWrapper) -> OpenAutomateWrapper.OACommandType\n", 
    "kind": "native_callable"
  }
}

### OpenAutomateWrapper.bwOAInit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

bwOAInit(arg0: unicode, arg1: OpenAutomateWrapper.CreateOAVersionStructWrapper, arg2: bool) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "bwOAInit(arg0: unicode, arg1: OpenAutomateWrapper.CreateOAVersionStructWrapper, arg2: bool) -> bool\n", 
    "kind": "native_callable"
  }
}

### OpenAutomateWrapper.bwOAPrepareForQuit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

bwOAPrepareForQuit() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "bwOAPrepareForQuit() -> None\n", 
    "kind": "native_callable"
  }
}

### OpenAutomateWrapper.bwOARegisterApp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

bwOARegisterApp() -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "bwOARegisterApp() -> bool\n", 
    "kind": "native_callable"
  }
}

### OpenAutomateWrapper.bwOAStartBenchmark

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

bwOAStartBenchmark() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "bwOAStartBenchmark() -> None\n", 
    "kind": "native_callable"
  }
}

### OpenAutomateWrapper.eOAComparisonOpType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  COMP_OP_NOT_EQUAL

  COMP_OP_EQUAL

  COMP_OP_INVALID

  COMP_OP_LESS

  COMP_OP_GREATER

  COMP_OP_LESS_OR_EQUAL

  COMP_OP_GREATER_OR_EQUAL

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMP_OP_EQUAL", 
    "COMP_OP_GREATER", 
    "COMP_OP_GREATER_OR_EQUAL", 
    "COMP_OP_INVALID", 
    "COMP_OP_LESS", 
    "COMP_OP_LESS_OR_EQUAL", 
    "COMP_OP_NOT_EQUAL", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### OpenAutomateWrapper.eOAComparisonOpType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OpenAutomateWrapper.eOAComparisonOpType"
}

### OpenAutomateWrapper.eOAOptionDataType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  TYPE_ENUM

  TYPE_INT

  TYPE_STRING

  TYPE_INVALID

  TYPE_FLOAT

  TYPE_BOOL

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "TYPE_BOOL", 
    "TYPE_ENUM", 
    "TYPE_FLOAT", 
    "TYPE_INT", 
    "TYPE_INVALID", 
    "TYPE_STRING", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### OpenAutomateWrapper.eOAOptionDataType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OpenAutomateWrapper.eOAOptionDataType"
}

### OpenAutomateWrapper.getOpenAutomateArgument

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getOpenAutomateArgument() -> unicode


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getOpenAutomateArgument() -> unicode\n", 
    "kind": "native_callable"
  }
}

### OpenAutomateWrapper.getOpenAutomateTestArgument

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getOpenAutomateTestArgument() -> unicode


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getOpenAutomateTestArgument() -> unicode\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- OpenAutomateWrapper.CreateOACommandWrapper — DECLARES_PROPERTY → OpenAutomateWrapper.CreateOACommandWrapper.benchmark (Runtime property descriptor)
- OpenAutomateWrapper.CreateOACommandWrapper — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- OpenAutomateWrapper.CreateOANamedOptionWrapper — DECLARES_METHOD → OpenAutomateWrapper.CreateOANamedOptionWrapper.setComparison (Runtime class dictionary)
- OpenAutomateWrapper.CreateOANamedOptionWrapper — DECLARES_PROPERTY → OpenAutomateWrapper.CreateOANamedOptionWrapper.comparisonOp (Runtime property descriptor)
- OpenAutomateWrapper.CreateOANamedOptionWrapper — DECLARES_PROPERTY → OpenAutomateWrapper.CreateOANamedOptionWrapper.dataType (Runtime property descriptor)
- OpenAutomateWrapper.CreateOANamedOptionWrapper — DECLARES_PROPERTY → OpenAutomateWrapper.CreateOANamedOptionWrapper.enumValue (Runtime property descriptor)
- OpenAutomateWrapper.CreateOANamedOptionWrapper — DECLARES_PROPERTY → OpenAutomateWrapper.CreateOANamedOptionWrapper.maxValueFloat (Runtime property descriptor)
- OpenAutomateWrapper.CreateOANamedOptionWrapper — DECLARES_PROPERTY → OpenAutomateWrapper.CreateOANamedOptionWrapper.maxValueInt (Runtime property descriptor)
- OpenAutomateWrapper.CreateOANamedOptionWrapper — DECLARES_PROPERTY → OpenAutomateWrapper.CreateOANamedOptionWrapper.minValueFloat (Runtime property descriptor)
- OpenAutomateWrapper.CreateOANamedOptionWrapper — DECLARES_PROPERTY → OpenAutomateWrapper.CreateOANamedOptionWrapper.minValueInt (Runtime property descriptor)
- OpenAutomateWrapper.CreateOANamedOptionWrapper — DECLARES_PROPERTY → OpenAutomateWrapper.CreateOANamedOptionWrapper.name (Runtime property descriptor)
- OpenAutomateWrapper.CreateOANamedOptionWrapper — DECLARES_PROPERTY → OpenAutomateWrapper.CreateOANamedOptionWrapper.numSteps (Runtime property descriptor)
- OpenAutomateWrapper.CreateOANamedOptionWrapper — DECLARES_PROPERTY → OpenAutomateWrapper.CreateOANamedOptionWrapper.parentName (Runtime property descriptor)
- OpenAutomateWrapper.CreateOANamedOptionWrapper — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- OpenAutomateWrapper.CreateOAVersionStructWrapper — DECLARES_PROPERTY → OpenAutomateWrapper.CreateOAVersionStructWrapper.build (Runtime property descriptor)
- OpenAutomateWrapper.CreateOAVersionStructWrapper — DECLARES_PROPERTY → OpenAutomateWrapper.CreateOAVersionStructWrapper.custom (Runtime property descriptor)
- OpenAutomateWrapper.CreateOAVersionStructWrapper — DECLARES_PROPERTY → OpenAutomateWrapper.CreateOAVersionStructWrapper.major (Runtime property descriptor)
- OpenAutomateWrapper.CreateOAVersionStructWrapper — DECLARES_PROPERTY → OpenAutomateWrapper.CreateOAVersionStructWrapper.minor (Runtime property descriptor)
- OpenAutomateWrapper.CreateOAVersionStructWrapper — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- OpenAutomateWrapper.OACommandType — DECLARES_PROPERTY → OpenAutomateWrapper.OACommandType.name (Runtime property descriptor)
- OpenAutomateWrapper.OACommandType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- OpenAutomateWrapper.eOAComparisonOpType — DECLARES_PROPERTY → OpenAutomateWrapper.eOAComparisonOpType.name (Runtime property descriptor)
- OpenAutomateWrapper.eOAComparisonOpType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- OpenAutomateWrapper.eOAOptionDataType — DECLARES_PROPERTY → OpenAutomateWrapper.eOAOptionDataType.name (Runtime property descriptor)
- OpenAutomateWrapper.eOAOptionDataType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:07Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 25 relationships.
