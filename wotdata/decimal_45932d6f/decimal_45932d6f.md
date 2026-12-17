# decimal runtime API

- Module: decimal
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:00Z
- Symbols: 229
- Resources: 0

## Runtime symbols

### decimal

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 72, 
  "attribute_names": [
    "BasicContext", 
    "Clamped", 
    "Context", 
    "ConversionSyntax", 
    "Decimal", 
    "DecimalException", 
    "DecimalTuple", 
    "DefaultContext", 
    "DivisionByZero", 
    "DivisionImpossible", 
    "DivisionUndefined", 
    "ExtendedContext", 
    "Inexact", 
    "InvalidContext", 
    "InvalidOperation", 
    "Overflow", 
    "ROUND_05UP", 
    "ROUND_CEILING", 
    "ROUND_DOWN", 
    "ROUND_FLOOR", 
    "ROUND_HALF_DOWN", 
    "ROUND_HALF_EVEN", 
    "ROUND_HALF_UP", 
    "ROUND_UP", 
    "Rounded", 
    "Subnormal", 
    "Underflow", 
    "_ContextManager", 
    "_Infinity", 
    "_Log10Memoize", 
    "_NaN", 
    "_NegativeInfinity", 
    "_NegativeOne", 
    "_One", 
    "_SignedInfinity", 
    "_WorkRep", 
    "_Zero", 
    "_all_zeros", 
    "_condition_map", 
    "_convert_other", 
    "_dec_from_triple", 
    "_decimal_lshift_exact", 
    "_dexp", 
    "_div_nearest", 
    "_dlog", 
    "_dlog10", 
    "_dpower", 
    "_exact_half", 
    "_format_align", 
    "_format_number", 
    "_format_sign", 
    "_group_lengths", 
    "_iexp", 
    "_ilog", 
    "_insert_thousands_sep", 
    "_locale", 
    "_log10_digits", 
    "_log10_lb", 
    "_math", 
    "_namedtuple", 
    "_nbits", 
    "_normalize", 
    "_numbers", 
    "_parse_format_specifier", 
    "_parse_format_specifier_regex", 
    "_parser", 
    "_rshift_nearest", 
    "_signals", 
    "_sqrt_nearest", 
    "getcontext", 
    "localcontext", 
    "setcontext"
  ]
}

### decimal.BasicContext

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "flags", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ignored_flags", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "Emin", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "rounding", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "Emax", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_clamp", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "capitals", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "prec", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "traps", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "decimal.Context"
}

### decimal.Clamped

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "decimal.DecimalException"
  ]
}

### decimal.Context

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "Etiny", 
    "Etop", 
    "_apply", 
    "_ignore_all_flags", 
    "_ignore_flags", 
    "_raise_error", 
    "_regard_flags", 
    "_set_rounding", 
    "_shallow_copy", 
    "abs", 
    "add", 
    "canonical", 
    "clear_flags", 
    "compare", 
    "compare_signal", 
    "compare_total", 
    "compare_total_mag", 
    "copy", 
    "copy_abs", 
    "copy_decimal", 
    "copy_negate", 
    "copy_sign", 
    "create_decimal", 
    "create_decimal_from_float", 
    "divide", 
    "divide_int", 
    "divmod", 
    "exp", 
    "fma", 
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
    "minus", 
    "multiply", 
    "next_minus", 
    "next_plus", 
    "next_toward", 
    "normalize", 
    "number_class", 
    "plus", 
    "power", 
    "quantize", 
    "radix", 
    "remainder", 
    "remainder_near", 
    "rotate", 
    "same_quantum", 
    "scaleb", 
    "shift", 
    "sqrt", 
    "subtract", 
    "to_eng_string", 
    "to_integral", 
    "to_integral_exact", 
    "to_integral_value", 
    "to_sci_string"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### decimal.Context.Etiny

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.Etop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context._apply

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context._ignore_all_flags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context._ignore_flags

- Kind: method
- Signature: (self, *flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3878, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### decimal.Context._raise_error

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "condition", 
      "explanation"
    ], 
    "code_flags": 71, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3852, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### decimal.Context._regard_flags

- Kind: method
- Signature: (self, *flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3885, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### decimal.Context._set_rounding

- Kind: method
- Signature: (self, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context._shallow_copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.abs

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.add

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3978, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.canonical

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.clear_flags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.compare

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.compare_signal

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4049, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.compare_total

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4084, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.compare_total_mag

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.copy_abs

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.copy_decimal

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.copy_negate

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.copy_sign

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.create_decimal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "num"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.create_decimal_from_float

- Kind: method
- Signature: (self, f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "f"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3939, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.divide

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.divide_int

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.divmod

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.exp

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.fma

- Kind: method
- Signature: (self, a, b, c)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "a", 
      "b", 
      "c"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.is_canonical

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.is_finite

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.is_infinite

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.is_nan

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.is_normal

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.is_qnan

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.is_signed

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.is_snan

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.is_subnormal

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.is_zero

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.ln

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.log10

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.logb

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.logical_and

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.logical_invert

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.logical_or

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.logical_xor

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.max

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.max_mag

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.min

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.min_mag

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.minus

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.multiply

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.next_minus

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.next_plus

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.next_toward

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.normalize

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.number_class

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.plus

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.power

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "a", 
      "b", 
      "modulo"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 4965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.quantize

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.radix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.remainder

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.remainder_near

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.rotate

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.same_quantum

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.scaleb

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.shift

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.sqrt

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.subtract

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.to_eng_string

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.to_integral

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.to_integral_exact

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.to_integral_value

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.Context.to_sci_string

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Context", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.ConversionSyntax

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handle"
  ], 
  "bases": [
    "decimal.InvalidOperation"
  ]
}

### decimal.ConversionSyntax.handle

- Kind: method
- Signature: (self, context, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.ConversionSyntax", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### decimal.Decimal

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

### decimal.Decimal._check_nans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._compare_check_nans

- Kind: method
- Signature: (self, other, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._divide

- Kind: method
- Signature: (self, other, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._fill_logical

- Kind: method
- Signature: (self, context, opa, opb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._fix

- Kind: method
- Signature: (self, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._fix_nan

- Kind: method
- Signature: (self, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._iseven

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._isinfinity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._isinteger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._islogical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._isnan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._ln_exp_bound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._log10_exp_bound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._power_exact

- Kind: method
- Signature: (self, other, p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._power_modulo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._rescale

- Kind: method
- Signature: (self, exp, rounding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._round

- Kind: method
- Signature: (self, places, rounding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._round_05up

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._round_ceiling

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._round_down

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._round_floor

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._round_half_down

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._round_half_even

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._round_half_up

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal._round_up

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.adjusted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.as_tuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.canonical

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.compare

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.compare_signal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.compare_total

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.compare_total_mag

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.conjugate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.copy_abs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.copy_negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.copy_sign

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.exp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.fma

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.from_float

- Kind: method
- Signature: (cls, f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.imag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.is_canonical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.is_finite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.is_infinite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.is_nan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.is_normal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.is_qnan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.is_signed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.is_snan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.is_subnormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.is_zero

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.ln

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.log10

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.logb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.logical_and

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.logical_invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.logical_or

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.logical_xor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.max

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.max_mag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.min

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.min_mag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.next_minus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.next_plus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.next_toward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.normalize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.number_class

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.quantize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.radix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.real

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "decimal.Decimal"
}

### decimal.Decimal.remainder_near

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.rotate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.same_quantum

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.scaleb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.shift

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.sqrt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.to_eng_string

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.to_integral

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.to_integral_exact

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.Decimal.to_integral_value

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Decimal", 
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

### decimal.DecimalException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handle"
  ], 
  "bases": [
    "exceptions.ArithmeticError"
  ]
}

### decimal.DecimalException.handle

- Kind: method
- Signature: (self, context, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.DecimalException", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### decimal.DecimalTuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DecimalTuple(sign, digits, exponent)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "digits", 
    "exponent", 
    "sign"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### decimal.DecimalTuple._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.DecimalTuple", 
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

### decimal.DecimalTuple._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DecimalTuple object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "decimal.DecimalTuple", 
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

### decimal.DecimalTuple._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DecimalTuple object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "decimal.DecimalTuple", 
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

### decimal.DecimalTuple.digits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "decimal.DecimalTuple"
}

### decimal.DecimalTuple.exponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "decimal.DecimalTuple"
}

### decimal.DecimalTuple.sign

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "decimal.DecimalTuple"
}

### decimal.DefaultContext

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "flags", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ignored_flags", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "Emin", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "rounding", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "Emax", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_clamp", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "capitals", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "prec", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "traps", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "decimal.Context"
}

### decimal.DivisionByZero

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handle"
  ], 
  "bases": [
    "decimal.DecimalException", 
    "exceptions.ZeroDivisionError"
  ]
}

### decimal.DivisionByZero.handle

- Kind: method
- Signature: (self, context, sign, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.DivisionByZero", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "context", 
      "sign"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### decimal.DivisionImpossible

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handle"
  ], 
  "bases": [
    "decimal.InvalidOperation"
  ]
}

### decimal.DivisionImpossible.handle

- Kind: method
- Signature: (self, context, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.DivisionImpossible", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### decimal.DivisionUndefined

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handle"
  ], 
  "bases": [
    "decimal.InvalidOperation", 
    "exceptions.ZeroDivisionError"
  ]
}

### decimal.DivisionUndefined.handle

- Kind: method
- Signature: (self, context, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.DivisionUndefined", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### decimal.ExtendedContext

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "flags", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ignored_flags", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "Emin", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "rounding", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "Emax", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_clamp", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "capitals", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "prec", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "traps", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "decimal.Context"
}

### decimal.Inexact

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "decimal.DecimalException"
  ]
}

### decimal.InvalidContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handle"
  ], 
  "bases": [
    "decimal.InvalidOperation"
  ]
}

### decimal.InvalidContext.handle

- Kind: method
- Signature: (self, context, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.InvalidContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### decimal.InvalidOperation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handle"
  ], 
  "bases": [
    "decimal.DecimalException"
  ]
}

### decimal.InvalidOperation.handle

- Kind: method
- Signature: (self, context, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.InvalidOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### decimal.Overflow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handle"
  ], 
  "bases": [
    "decimal.Inexact", 
    "decimal.Rounded"
  ]
}

### decimal.Overflow.handle

- Kind: method
- Signature: (self, context, sign, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal.Overflow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "context", 
      "sign"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### decimal.ROUND_05UP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### decimal.ROUND_CEILING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### decimal.ROUND_DOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### decimal.ROUND_FLOOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### decimal.ROUND_HALF_DOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### decimal.ROUND_HALF_EVEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### decimal.ROUND_HALF_UP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### decimal.ROUND_UP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### decimal.Rounded

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "decimal.DecimalException"
  ]
}

### decimal.Subnormal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "decimal.DecimalException"
  ]
}

### decimal.Underflow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "decimal.Inexact", 
    "decimal.Rounded", 
    "decimal.Subnormal"
  ]
}

### decimal._ContextManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### decimal._Log10Memoize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getdigits"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### decimal._Log10Memoize.getdigits

- Kind: method
- Signature: (self, p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "decimal._Log10Memoize", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "p"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._WorkRep

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "exp", 
    "int", 
    "sign"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### decimal._all_zeros

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "match(string[, pos[, endpos]]) --> match object or None.\n    Matches zero or more characters at the beginning of the string", 
    "kind": "native_callable"
  }
}

### decimal._convert_other

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "other", 
      "raiseit", 
      "allow_float"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._dec_from_triple

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "sign", 
      "coefficient", 
      "exponent", 
      "special"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 3724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._decimal_lshift_exact

- Kind: function
- Signature: (n, e)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "n", 
      "e"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._dexp

- Kind: function
- Signature: (c, e, p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "c", 
      "e", 
      "p"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._div_nearest

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._dlog

- Kind: function
- Signature: (c, e, p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "c", 
      "e", 
      "p"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._dlog10

- Kind: function
- Signature: (c, e, p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "c", 
      "e", 
      "p"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._dpower

- Kind: function
- Signature: (xc, xe, yc, ye, p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "xc", 
      "xe", 
      "yc", 
      "ye", 
      "p"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._exact_half

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "match(string[, pos[, endpos]]) --> match object or None.\n    Matches zero or more characters at the beginning of the string", 
    "kind": "native_callable"
  }
}

### decimal._format_align

- Kind: function
- Signature: (sign, body, spec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "sign", 
      "body", 
      "spec"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 6063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._format_number

- Kind: function
- Signature: (is_negative, intpart, fracpart, exp, spec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "is_negative", 
      "intpart", 
      "fracpart", 
      "exp", 
      "spec"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 6166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._format_sign

- Kind: function
- Signature: (is_negative, spec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "is_negative", 
      "spec"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 6156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._group_lengths

- Kind: function
- Signature: (grouping)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "grouping"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 6096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._iexp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "M", 
      "L"
    ], 
    "code_flags": 67, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._ilog

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "M", 
      "L"
    ], 
    "code_flags": 67, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._insert_thousands_sep

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "digits", 
      "spec", 
      "min_width"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 6119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._log10_digits

- Kind: function
- Signature: (self, p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "p"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._log10_lb

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "c", 
      "correction"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.dict>"
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._namedtuple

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

### decimal._nbits

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "n", 
      "correction"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.dict>"
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._normalize

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "op1", 
      "op2", 
      "prec"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._parse_format_specifier

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "format_spec", 
      "_localeconv"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._parser

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "match(string[, pos[, endpos]]) --> match object or None.\n    Matches zero or more characters at the beginning of the string", 
    "kind": "native_callable"
  }
}

### decimal._rshift_nearest

- Kind: function
- Signature: (x, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "shift"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal._sqrt_nearest

- Kind: function
- Signature: (n, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "n", 
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 5535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.getcontext

- Kind: function
- Signature: (_local=<thread._local object at 0x0000000044E47A08>)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_local"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:thread._local>"
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.localcontext

- Kind: function
- Signature: (ctx=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### decimal.setcontext

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "context", 
      "_local"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:thread._local>"
    ], 
    "filename": "scripts/common/Lib/decimal.py", 
    "first_line": 454, 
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

- decimal.Clamped — INHERITS → decimal.DecimalException (Runtime class __bases__)
- decimal.Context — DECLARES_METHOD → decimal.Context.Etiny (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.Etop (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context._apply (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context._ignore_all_flags (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context._ignore_flags (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context._raise_error (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context._regard_flags (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context._set_rounding (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context._shallow_copy (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.abs (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.add (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.canonical (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.clear_flags (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.compare (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.compare_signal (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.compare_total (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.compare_total_mag (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.copy (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.copy_abs (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.copy_decimal (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.copy_negate (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.copy_sign (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.create_decimal (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.create_decimal_from_float (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.divide (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.divide_int (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.divmod (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.exp (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.fma (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.is_canonical (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.is_finite (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.is_infinite (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.is_nan (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.is_normal (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.is_qnan (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.is_signed (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.is_snan (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.is_subnormal (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.is_zero (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.ln (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.log10 (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.logb (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.logical_and (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.logical_invert (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.logical_or (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.logical_xor (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.max (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.max_mag (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.min (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.min_mag (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.minus (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.multiply (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.next_minus (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.next_plus (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.next_toward (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.normalize (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.number_class (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.plus (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.power (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.quantize (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.radix (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.remainder (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.remainder_near (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.rotate (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.same_quantum (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.scaleb (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.shift (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.sqrt (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.subtract (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.to_eng_string (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.to_integral (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.to_integral_exact (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.to_integral_value (Runtime class dictionary)
- decimal.Context — DECLARES_METHOD → decimal.Context.to_sci_string (Runtime class dictionary)
- decimal.Context — INHERITS → __builtin__.object (Runtime class __bases__)
- decimal.ConversionSyntax — DECLARES_METHOD → decimal.ConversionSyntax.handle (Runtime class dictionary)
- decimal.ConversionSyntax — INHERITS → decimal.InvalidOperation (Runtime class __bases__)
- decimal.DecimalException — DECLARES_METHOD → decimal.DecimalException.handle (Runtime class dictionary)
- decimal.DecimalException — INHERITS → exceptions.ArithmeticError (Runtime class __bases__)
- decimal.DecimalTuple — DECLARES_METHOD → decimal.DecimalTuple._asdict (Runtime class dictionary)
- decimal.DecimalTuple — DECLARES_METHOD → decimal.DecimalTuple._make (Runtime class dictionary)
- decimal.DecimalTuple — DECLARES_METHOD → decimal.DecimalTuple._replace (Runtime class dictionary)
- decimal.DecimalTuple — DECLARES_PROPERTY → decimal.DecimalTuple.digits (Runtime property descriptor)
- decimal.DecimalTuple — DECLARES_PROPERTY → decimal.DecimalTuple.exponent (Runtime property descriptor)
- decimal.DecimalTuple — DECLARES_PROPERTY → decimal.DecimalTuple.sign (Runtime property descriptor)
- decimal.DecimalTuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._check_nans (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._cmp (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._compare_check_nans (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._divide (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._fill_logical (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._fix (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._fix_nan (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._iseven (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._isinfinity (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._isinteger (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._islogical (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._isnan (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._ln_exp_bound (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._log10_exp_bound (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._power_exact (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._power_modulo (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._rescale (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._round (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._round_05up (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._round_ceiling (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._round_down (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._round_floor (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._round_half_down (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._round_half_even (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._round_half_up (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal._round_up (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.adjusted (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.as_tuple (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.canonical (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.compare (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.compare_signal (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.compare_total (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.compare_total_mag (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.conjugate (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.copy_abs (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.copy_negate (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.copy_sign (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.exp (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.fma (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.from_float (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.is_canonical (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.is_finite (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.is_infinite (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.is_nan (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.is_normal (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.is_qnan (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.is_signed (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.is_snan (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.is_subnormal (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.is_zero (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.ln (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.log10 (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.logb (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.logical_and (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.logical_invert (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.logical_or (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.logical_xor (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.max (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.max_mag (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.min (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.min_mag (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.next_minus (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.next_plus (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.next_toward (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.normalize (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.number_class (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.quantize (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.radix (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.remainder_near (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.rotate (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.same_quantum (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.scaleb (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.shift (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.sqrt (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.to_eng_string (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.to_integral (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.to_integral_exact (Runtime class dictionary)
- decimal.Decimal — DECLARES_METHOD → decimal.Decimal.to_integral_value (Runtime class dictionary)
- decimal.Decimal — DECLARES_PROPERTY → decimal.Decimal.imag (Runtime property descriptor)
- decimal.Decimal — DECLARES_PROPERTY → decimal.Decimal.real (Runtime property descriptor)
- decimal.Decimal — INHERITS → __builtin__.object (Runtime class __bases__)
- decimal.DivisionByZero — DECLARES_METHOD → decimal.DivisionByZero.handle (Runtime class dictionary)
- decimal.DivisionByZero — INHERITS → decimal.DecimalException (Runtime class __bases__)
- decimal.DivisionByZero — INHERITS → exceptions.ZeroDivisionError (Runtime class __bases__)
- decimal.DivisionImpossible — DECLARES_METHOD → decimal.DivisionImpossible.handle (Runtime class dictionary)
- decimal.DivisionImpossible — INHERITS → decimal.InvalidOperation (Runtime class __bases__)
- decimal.DivisionUndefined — DECLARES_METHOD → decimal.DivisionUndefined.handle (Runtime class dictionary)
- decimal.DivisionUndefined — INHERITS → decimal.InvalidOperation (Runtime class __bases__)
- decimal.DivisionUndefined — INHERITS → exceptions.ZeroDivisionError (Runtime class __bases__)
- decimal.Inexact — INHERITS → decimal.DecimalException (Runtime class __bases__)
- decimal.InvalidContext — DECLARES_METHOD → decimal.InvalidContext.handle (Runtime class dictionary)
- decimal.InvalidContext — INHERITS → decimal.InvalidOperation (Runtime class __bases__)
- decimal.InvalidOperation — DECLARES_METHOD → decimal.InvalidOperation.handle (Runtime class dictionary)
- decimal.InvalidOperation — INHERITS → decimal.DecimalException (Runtime class __bases__)
- decimal.Overflow — DECLARES_METHOD → decimal.Overflow.handle (Runtime class dictionary)
- decimal.Overflow — INHERITS → decimal.Inexact (Runtime class __bases__)
- decimal.Overflow — INHERITS → decimal.Rounded (Runtime class __bases__)
- decimal.Rounded — INHERITS → decimal.DecimalException (Runtime class __bases__)
- decimal.Subnormal — INHERITS → decimal.DecimalException (Runtime class __bases__)
- decimal.Underflow — INHERITS → decimal.Inexact (Runtime class __bases__)
- decimal.Underflow — INHERITS → decimal.Rounded (Runtime class __bases__)
- decimal.Underflow — INHERITS → decimal.Subnormal (Runtime class __bases__)
- decimal._ContextManager — INHERITS → __builtin__.object (Runtime class __bases__)
- decimal._Log10Memoize — DECLARES_METHOD → decimal._Log10Memoize.getdigits (Runtime class dictionary)
- decimal._Log10Memoize — INHERITS → __builtin__.object (Runtime class __bases__)
- decimal._WorkRep — INHERITS → __builtin__.object (Runtime class __bases__)
- decimal — EXPOSES_RUNTIME_INSTANCE → decimal.Context (Instance found in module global namespace)
- decimal — IMPORTS → locale (Runtime module namespace reference)
- decimal — IMPORTS → math (Runtime module namespace reference)
- decimal — IMPORTS → numbers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:00Z | runtime_introspection | Read-only REPL inventory: 229 symbols and 199 relationships.
