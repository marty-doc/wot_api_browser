# future.builtins.newround runtime API

- Module: future.builtins.newround
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:30Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### future.builtins.newround

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Decimal", 
    "PY26", 
    "PYPY", 
    "ROUND_HALF_EVEN", 
    "bind_method", 
    "division", 
    "from_float_26", 
    "newround"
  ]
}

### future.builtins.newround.Decimal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "_check_nans", 
    "_cmp", 
    "_compare_check_nans", 
    "_divide", 
    "_exp", 
    "_fill_logical", 
    "_fix", 
    "_fix_nan", 
    "_int", 
    "_is_special", 
    "_iseven", 
    "_isinfinity", 
    "_isinteger", 
    "_islogical", 
    "_isnan", 
    "_ln_exp_bound", 
    "_log10_exp_bound", 
    "_pick_rounding_function", 
    "_power_exact", 
    "_power_modulo", 
    "_rescale", 
    "_round", 
    "_round_05up", 
    "_round_ceiling", 
    "_round_down", 
    "_round_floor", 
    "_round_half_down", 
    "_round_half_even", 
    "_round_half_up", 
    "_round_up", 
    "_sign", 
    "adjusted", 
    "as_tuple", 
    "canonical", 
    "compare", 
    "compare_signal", 
    "compare_total", 
    "compare_total_mag", 
    "conjugate", 
    "copy_abs", 
    "copy_negate", 
    "copy_sign", 
    "exp", 
    "fma", 
    "from_float", 
    "imag", 
    "is_canonical", 
    "is_finite", 
    "is_infinite", 
    "is_nan", 
    "is_normal", 
    "is_qnan", 
    "is_signed", 
    "is_snan", 
    "is_subnormal", 
    "is_zero", 
    "ln", 
    "log10", 
    "logb", 
    "logical_and", 
    "logical_invert", 
    "logical_or", 
    "logical_xor", 
    "max", 
    "max_mag", 
    "min", 
    "min_mag", 
    "next_minus", 
    "next_plus", 
    "next_toward", 
    "normalize", 
    "number_class", 
    "quantize", 
    "radix", 
    "real", 
    "remainder_near", 
    "rotate", 
    "same_quantum", 
    "scaleb", 
    "shift", 
    "sqrt", 
    "to_eng_string", 
    "to_integral", 
    "to_integral_exact", 
    "to_integral_value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.builtins.newround.Decimal._check_nans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._compare_check_nans

- Kind: method
- Signature: (self, other, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._divide

- Kind: method
- Signature: (self, other, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._fill_logical

- Kind: method
- Signature: (self, context, opa, opb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "context", 
      "opa", 
      "opb"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._fix

- Kind: method
- Signature: (self, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._fix_nan

- Kind: method
- Signature: (self, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._iseven

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2795, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._isinfinity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._isinteger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._islogical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._isnan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._ln_exp_bound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3061, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._log10_exp_bound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._power_exact

- Kind: method
- Signature: (self, other, p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "p"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._power_modulo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "other", 
      "modulo", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._rescale

- Kind: method
- Signature: (self, exp, rounding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "exp", 
      "rounding"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._round

- Kind: method
- Signature: (self, places, rounding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "places", 
      "rounding"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._round_05up

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prec"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._round_ceiling

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prec"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._round_down

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prec"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._round_floor

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prec"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._round_half_down

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prec"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._round_half_even

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prec"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._round_half_up

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prec"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal._round_up

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prec"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.adjusted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.as_tuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.canonical

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.compare

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.compare_signal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.compare_total

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.compare_total_mag

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.conjugate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.copy_abs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.copy_negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.copy_sign

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.exp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.fma

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "other", 
      "third", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1807, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.from_float

- Kind: method
- Signature: (cls, f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "f"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.imag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.builtins.newround.Decimal"
}

### future.builtins.newround.Decimal.is_canonical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.is_finite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.is_infinite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.is_nan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.is_normal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3029, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.is_qnan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.is_signed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.is_snan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.is_subnormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3049, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.is_zero

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.ln

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3086, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.log10

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.logb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.logical_and

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.logical_invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.logical_or

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.logical_xor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.max

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.max_mag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.min

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.min_mag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.next_minus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.next_plus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.next_toward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.normalize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.number_class

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.quantize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "exp", 
      "rounding", 
      "context", 
      "watchexp"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.radix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.real

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.builtins.newround.Decimal"
}

### future.builtins.newround.Decimal.remainder_near

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.rotate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.same_quantum

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.scaleb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.shift

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.sqrt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.to_eng_string

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 1050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.to_integral

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rounding", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.to_integral_exact

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rounding", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.Decimal.to_integral_value

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.newround.Decimal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rounding", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 2592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.PY26

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.builtins.newround.PYPY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.builtins.newround.ROUND_HALF_EVEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### future.builtins.newround.bind_method

- Kind: function
- Signature: (cls, name, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "func"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.from_float_26

- Kind: function
- Signature: (f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "f"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/newround.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newround.newround

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "number", 
      "ndigits"
    ], 
    "code_flags": 8259, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/newround.py", 
    "first_line": 13, 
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

- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._check_nans (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._cmp (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._compare_check_nans (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._divide (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._fill_logical (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._fix (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._fix_nan (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._iseven (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._isinfinity (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._isinteger (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._islogical (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._isnan (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._ln_exp_bound (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._log10_exp_bound (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._power_exact (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._power_modulo (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._rescale (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._round (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._round_05up (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._round_ceiling (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._round_down (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._round_floor (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._round_half_down (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._round_half_even (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._round_half_up (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal._round_up (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.adjusted (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.as_tuple (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.canonical (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.compare (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.compare_signal (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.compare_total (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.compare_total_mag (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.conjugate (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.copy_abs (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.copy_negate (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.copy_sign (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.exp (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.fma (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.from_float (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.is_canonical (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.is_finite (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.is_infinite (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.is_nan (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.is_normal (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.is_qnan (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.is_signed (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.is_snan (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.is_subnormal (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.is_zero (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.ln (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.log10 (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.logb (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.logical_and (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.logical_invert (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.logical_or (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.logical_xor (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.max (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.max_mag (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.min (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.min_mag (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.next_minus (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.next_plus (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.next_toward (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.normalize (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.number_class (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.quantize (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.radix (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.remainder_near (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.rotate (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.same_quantum (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.scaleb (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.shift (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.sqrt (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.to_eng_string (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.to_integral (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.to_integral_exact (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_METHOD → future.builtins.newround.Decimal.to_integral_value (Runtime class dictionary)
- future.builtins.newround.Decimal — DECLARES_PROPERTY → future.builtins.newround.Decimal.imag (Runtime property descriptor)
- future.builtins.newround.Decimal — DECLARES_PROPERTY → future.builtins.newround.Decimal.real (Runtime property descriptor)
- future.builtins.newround.Decimal — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:30Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 81 relationships.
