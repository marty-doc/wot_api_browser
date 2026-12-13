# WoT runtime API

- Module: WoT
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:28Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### WoT

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "callable": true
}

### WoT.packAngleToUint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

packAngleToUint(arg0: float, arg1: int) -> int


Attributes JSON:
{
  "callable": true
}

### WoT.packAuxVehiclePhysicsData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

packAuxVehiclePhysicsData(arg0: float, arg1: float, arg2: float, arg3: float, arg4: float, arg5: float) -> int


Attributes JSON:
{
  "callable": true
}

### WoT.packWheelScroll

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

packWheelScroll(arg0: float) -> int


Attributes JSON:
{
  "callable": true
}

### WoT.packWheelSteering

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

packWheelSteering(arg0: float) -> int


Attributes JSON:
{
  "callable": true
}

### WoT.unpackAngleFromUint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

unpackAngleFromUint(arg0: int, arg1: int) -> float


Attributes JSON:
{
  "callable": true
}

### WoT.unpackAuxVehiclePhysicsData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

unpackAuxVehiclePhysicsData(arg0: int) -> Tuple[float, float, float, float, float, float]


Attributes JSON:
{
  "callable": true
}

### WoT.unpackWheelScroll

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

unpackWheelScroll(arg0: int) -> float


Attributes JSON:
{
  "callable": true
}

### WoT.unpackWheelSteering

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

unpackWheelSteering(arg0: int) -> float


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

- 2026-12-13T12:38:28Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 0 relationships.
