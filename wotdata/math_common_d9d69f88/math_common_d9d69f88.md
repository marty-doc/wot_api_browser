# math_common runtime API

- Module: math_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:02Z
- Symbols: 94
- Resources: 0

## Runtime symbols

### math_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "Decimal", 
    "PY3", 
    "ROUND_HALF_UP", 
    "Union", 
    "_CEIL_EPS", 
    "absolute_import", 
    "almostZero", 
    "ceil", 
    "ceilTo", 
    "decimal_round", 
    "division", 
    "floor", 
    "isAlmostEqual", 
    "round_py2_style", 
    "round_py2_style_int", 
    "trim"
  ]
}

### math_common.Decimal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 129, 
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

### math_common.Decimal._check_nans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._compare_check_nans

- Kind: method
- Signature: (self, other, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._divide

- Kind: method
- Signature: (self, other, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._fill_logical

- Kind: method
- Signature: (self, context, opa, opb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._fix

- Kind: method
- Signature: (self, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._fix_nan

- Kind: method
- Signature: (self, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._iseven

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._isinfinity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._isinteger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._islogical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._isnan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._ln_exp_bound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._log10_exp_bound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._power_exact

- Kind: method
- Signature: (self, other, p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._power_modulo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._rescale

- Kind: method
- Signature: (self, exp, rounding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round

- Kind: method
- Signature: (self, places, rounding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round_05up

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round_ceiling

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round_down

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round_floor

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round_half_down

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round_half_even

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round_half_up

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal._round_up

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.adjusted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.as_tuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.canonical

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.compare

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.compare_signal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.compare_total

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.compare_total_mag

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.conjugate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.copy_abs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.copy_negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.copy_sign

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.exp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.fma

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.from_float

- Kind: method
- Signature: (cls, f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.imag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_canonical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_finite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_infinite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_nan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_normal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_qnan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_signed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_snan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_subnormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.is_zero

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.ln

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.log10

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.logb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.logical_and

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.logical_invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.logical_or

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.logical_xor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.max

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.max_mag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.min

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.min_mag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.next_minus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.next_plus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.next_toward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.normalize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.number_class

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.quantize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.radix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.real

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.remainder_near

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.rotate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.same_quantum

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.scaleb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.shift

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.sqrt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.to_eng_string

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.to_integral

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.to_integral_exact

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.Decimal.to_integral_value

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_common.Decimal"
}

### math_common.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### math_common.ROUND_HALF_UP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### math_common._CEIL_EPS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### math_common.almostZero

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_common.ceil

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

Attributes JSON:
{
  "callable": true
}

### math_common.ceilTo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_common.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_common.floor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

floor(x)

Return the floor of x as a float.
This is the largest integral value <= x.

Attributes JSON:
{
  "callable": true
}

### math_common.isAlmostEqual

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_common.round_py2_style

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_common.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_common.trim

- Kind: function
- Signature: (v, min, max)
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

- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._check_nans (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._cmp (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._compare_check_nans (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._divide (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._fill_logical (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._fix (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._fix_nan (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._iseven (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._isinfinity (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._isinteger (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._islogical (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._isnan (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._ln_exp_bound (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._log10_exp_bound (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._power_exact (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._power_modulo (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._rescale (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._round (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._round_05up (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._round_ceiling (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._round_down (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._round_floor (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._round_half_down (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._round_half_even (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._round_half_up (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal._round_up (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.adjusted (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.as_tuple (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.canonical (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.compare (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.compare_signal (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.compare_total (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.compare_total_mag (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.conjugate (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.copy_abs (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.copy_negate (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.copy_sign (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.exp (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.fma (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.from_float (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.is_canonical (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.is_finite (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.is_infinite (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.is_nan (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.is_normal (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.is_qnan (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.is_signed (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.is_snan (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.is_subnormal (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.is_zero (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.ln (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.log10 (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.logb (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.logical_and (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.logical_invert (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.logical_or (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.logical_xor (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.max (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.max_mag (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.min (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.min_mag (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.next_minus (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.next_plus (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.next_toward (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.normalize (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.number_class (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.quantize (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.radix (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.remainder_near (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.rotate (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.same_quantum (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.scaleb (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.shift (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.sqrt (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.to_eng_string (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.to_integral (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.to_integral_exact (Runtime class dictionary)
- math_common.Decimal — DECLARES_METHOD → math_common.Decimal.to_integral_value (Runtime class dictionary)
- math_common.Decimal — DECLARES_PROPERTY → math_common.Decimal.imag (Runtime property descriptor)
- math_common.Decimal — DECLARES_PROPERTY → math_common.Decimal.real (Runtime property descriptor)
- math_common.Decimal — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:02Z | runtime_introspection | Read-only REPL inventory: 94 symbols and 81 relationships.
