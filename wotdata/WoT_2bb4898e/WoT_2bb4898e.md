# WoT runtime API

- Module: WoT
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:57Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### WoT

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "computeStabilisedVehicleMatrixU64", 
    "packAngleToUint", 
    "packAuxVehiclePhysicsData", 
    "packWheelScroll", 
    "packWheelSteering", 
    "unpackAngleFromUint", 
    "unpackAuxVehiclePhysicsData", 
    "unpackWheelScroll", 
    "unpackWheelSteering"
  ]
}

### WoT.computeStabilisedVehicleMatrixU64

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

computeStabilisedVehicleMatrixU64(arg0: Matrix, arg1: int) -> Matrix


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "computeStabilisedVehicleMatrixU64(arg0: Matrix, arg1: int) -> Matrix\n", 
    "kind": "native_callable"
  }
}

### WoT.packAngleToUint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

packAngleToUint(arg0: float, arg1: int) -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "packAngleToUint(arg0: float, arg1: int) -> int\n", 
    "kind": "native_callable"
  }
}

### WoT.packAuxVehiclePhysicsData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

packAuxVehiclePhysicsData(arg0: float, arg1: float, arg2: float, arg3: float, arg4: float, arg5: float) -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "packAuxVehiclePhysicsData(arg0: float, arg1: float, arg2: float, arg3: float, arg4: float, arg5: float) -> int\n", 
    "kind": "native_callable"
  }
}

### WoT.packWheelScroll

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

packWheelScroll(arg0: float) -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "packWheelScroll(arg0: float) -> int\n", 
    "kind": "native_callable"
  }
}

### WoT.packWheelSteering

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

packWheelSteering(arg0: float) -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "packWheelSteering(arg0: float) -> int\n", 
    "kind": "native_callable"
  }
}

### WoT.unpackAngleFromUint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

unpackAngleFromUint(arg0: int, arg1: int) -> float


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "unpackAngleFromUint(arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### WoT.unpackAuxVehiclePhysicsData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

unpackAuxVehiclePhysicsData(arg0: int) -> Tuple[float, float, float, float, float, float]


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "unpackAuxVehiclePhysicsData(arg0: int) -> Tuple[float, float, float, float, float, float]\n", 
    "kind": "native_callable"
  }
}

### WoT.unpackWheelScroll

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

unpackWheelScroll(arg0: int) -> float


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "unpackWheelScroll(arg0: int) -> float\n", 
    "kind": "native_callable"
  }
}

### WoT.unpackWheelSteering

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

unpackWheelSteering(arg0: int) -> float


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "unpackWheelSteering(arg0: int) -> float\n", 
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

- 2026-12-17T13:15:57Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 0 relationships.
