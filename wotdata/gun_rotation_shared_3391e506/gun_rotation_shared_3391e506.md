# gun_rotation_shared runtime API

- Module: gun_rotation_shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:57Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gun_rotation_shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
    "isnan", 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "minBound", 
      "value", 
      "maxBound"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/gun_rotation_shared.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gun_rotation_shared.calcGunPitchCorrection

- Kind: function
- Signature: (turretYaw, turretPitch, gunJointPitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "turretYaw", 
      "turretPitch", 
      "gunJointPitch"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/gun_rotation_shared.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gun_rotation_shared.calcPitchLimitsFromDesc

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "turretYaw", 
      "pitchLimitsDesc", 
      "turretPitch", 
      "gunJointPitch"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.0", 
      "0.0"
    ], 
    "filename": "scripts/common/gun_rotation_shared.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gun_rotation_shared.decodeAngleFromUint

- Kind: function
- Signature: (code, bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "code", 
      "bits"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/gun_rotation_shared.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gun_rotation_shared.decodeGunAngles

- Kind: function
- Signature: (code, pitchLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "code", 
      "pitchLimits"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/gun_rotation_shared.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gun_rotation_shared.decodeRestrictedValueFromUint

- Kind: function
- Signature: (code, bits, minBound, maxBound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "code", 
      "bits", 
      "minBound", 
      "maxBound"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/gun_rotation_shared.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gun_rotation_shared.encodeAngleToUint

- Kind: function
- Signature: (angle, bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "angle", 
      "bits"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/gun_rotation_shared.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gun_rotation_shared.encodeGunAngles

- Kind: function
- Signature: (yaw, pitch, pitchLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "yaw", 
      "pitch", 
      "pitchLimits"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/gun_rotation_shared.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gun_rotation_shared.encodeRestrictedValueToUint

- Kind: function
- Signature: (angle, bits, minBound, maxBound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "angle", 
      "bits", 
      "minBound", 
      "maxBound"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/gun_rotation_shared.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gun_rotation_shared.fabs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

fabs(x)

Return the absolute value of the float x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "fabs(x)\n\nReturn the absolute value of the float x.", 
    "kind": "native_callable"
  }
}

### gun_rotation_shared.getLocalAimPoint

- Kind: function
- Signature: (vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/gun_rotation_shared.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gun_rotation_shared.isnan

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isnan(x) -> bool

Check if float x is not a number (NaN).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isnan(x) -> bool\n\nCheck if float x is not a number (NaN).", 
    "kind": "native_callable"
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T12:49:57Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 2 relationships.
