# NetworkFilters runtime API

- Module: NetworkFilters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:24Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### NetworkFilters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FloatFilterRetriever", 
    "FloatLatencyDelayingFilter"
  ]
}

### NetworkFilters.FloatFilterRetriever

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "setupFilter", 
    "value", 
    "value_gen"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### NetworkFilters.FloatFilterRetriever.setupFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setupFilter(self: NetworkFilters.FloatFilterRetriever, arg0: NetworkFilters.FloatLatencyDelayingFilter) -> None


Attributes JSON:
{
  "owner_class": "NetworkFilters.FloatFilterRetriever", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setupFilter(self: NetworkFilters.FloatFilterRetriever, arg0: NetworkFilters.FloatLatencyDelayingFilter) -> None\n", 
    "kind": "native_callable"
  }
}

### NetworkFilters.FloatFilterRetriever.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "NetworkFilters.FloatFilterRetriever"
}

### NetworkFilters.FloatFilterRetriever.value_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

value_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<float>


Attributes JSON:
{
  "owner_class": "NetworkFilters.FloatFilterRetriever", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "value_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<float>\n", 
    "kind": "native_callable"
  }
}

### NetworkFilters.FloatLatencyDelayingFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "input", 
    "output"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### NetworkFilters.FloatLatencyDelayingFilter.input

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

input(self: NetworkFilters.FloatLatencyDelayingFilter, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "NetworkFilters.FloatLatencyDelayingFilter", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "input(self: NetworkFilters.FloatLatencyDelayingFilter, arg0: float, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### NetworkFilters.FloatLatencyDelayingFilter.output

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

output(self: NetworkFilters.FloatLatencyDelayingFilter, arg0: float) -> Optional[float]


Attributes JSON:
{
  "owner_class": "NetworkFilters.FloatLatencyDelayingFilter", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "output(self: NetworkFilters.FloatLatencyDelayingFilter, arg0: float) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- NetworkFilters.FloatFilterRetriever — DECLARES_METHOD → NetworkFilters.FloatFilterRetriever.setupFilter (Runtime class dictionary)
- NetworkFilters.FloatFilterRetriever — DECLARES_METHOD → NetworkFilters.FloatFilterRetriever.value_gen (Runtime class dictionary)
- NetworkFilters.FloatFilterRetriever — DECLARES_PROPERTY → NetworkFilters.FloatFilterRetriever.value (Runtime property descriptor)
- NetworkFilters.FloatFilterRetriever — INHERITS → CGF.IComponent (Runtime class __bases__)
- NetworkFilters.FloatLatencyDelayingFilter — DECLARES_METHOD → NetworkFilters.FloatLatencyDelayingFilter.input (Runtime class dictionary)
- NetworkFilters.FloatLatencyDelayingFilter — DECLARES_METHOD → NetworkFilters.FloatLatencyDelayingFilter.output (Runtime class dictionary)
- NetworkFilters.FloatLatencyDelayingFilter — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:24Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
