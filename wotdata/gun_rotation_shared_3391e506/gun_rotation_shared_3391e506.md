# gun_rotation_shared runtime API

- Module: gun_rotation_shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:12Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gun_rotation_shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BigWorld", 
    "Math", 
    "_clamp", 
    "absolute_import", 
    "calcGunPitchCorrection", 
    "calcPitchLimitsFromDesc", 
    "decodeAngleFromUint", 
    "decodeGunAngles", 
    "decodeRestrictedValueFromUint", 
    "division", 
    "encodeAngleToUint", 
    "encodeGunAngles", 
    "encodeRestrictedValueToUint", 
    "fabs", 
    "getLocalAimPoint", 
    "pi", 
    "round_py2_style_int"
  ]
}

### gun_rotation_shared._clamp

- Kind: function
- Signature: (minBound, value, maxBound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gun_rotation_shared.calcGunPitchCorrection

- Kind: function
- Signature: (turretYaw, turretPitch, gunJointPitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gun_rotation_shared.calcPitchLimitsFromDesc

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gun_rotation_shared.decodeAngleFromUint

- Kind: function
- Signature: (code, bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gun_rotation_shared.decodeGunAngles

- Kind: function
- Signature: (code, pitchLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gun_rotation_shared.decodeRestrictedValueFromUint

- Kind: function
- Signature: (code, bits, minBound, maxBound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gun_rotation_shared.encodeAngleToUint

- Kind: function
- Signature: (angle, bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gun_rotation_shared.encodeGunAngles

- Kind: function
- Signature: (yaw, pitch, pitchLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gun_rotation_shared.encodeRestrictedValueToUint

- Kind: function
- Signature: (angle, bits, minBound, maxBound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gun_rotation_shared.fabs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

fabs(x)

Return the absolute value of the float x.

Attributes JSON:
{
  "callable": true
}

### gun_rotation_shared.getLocalAimPoint

- Kind: function
- Signature: (vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gun_rotation_shared.pi

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gun_rotation_shared.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gun_rotation_shared — IMPORTS → BigWorld (Runtime module namespace reference)
- gun_rotation_shared — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:12Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 2 relationships.
