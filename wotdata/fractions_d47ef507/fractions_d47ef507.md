# fractions runtime API

- Module: fractions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:30Z
- Symbols: 98
- Resources: 0

## Runtime symbols

### fractions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "Decimal", 
    "Fraction", 
    "Rational", 
    "_RATIONAL_FORMAT", 
    "division", 
    "gcd", 
    "math", 
    "numbers", 
    "operator", 
    "re"
  ]
}

### fractions.Decimal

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

### fractions.Decimal._check_nans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._compare_check_nans

- Kind: method
- Signature: (self, other, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._divide

- Kind: method
- Signature: (self, other, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._fill_logical

- Kind: method
- Signature: (self, context, opa, opb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._fix

- Kind: method
- Signature: (self, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._fix_nan

- Kind: method
- Signature: (self, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._iseven

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._isinfinity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._isinteger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._islogical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._isnan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._ln_exp_bound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._log10_exp_bound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._power_exact

- Kind: method
- Signature: (self, other, p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._power_modulo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._rescale

- Kind: method
- Signature: (self, exp, rounding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._round

- Kind: method
- Signature: (self, places, rounding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._round_05up

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._round_ceiling

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._round_down

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._round_floor

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._round_half_down

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._round_half_even

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._round_half_up

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal._round_up

- Kind: method
- Signature: (self, prec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.adjusted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.as_tuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.canonical

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.compare

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.compare_signal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.compare_total

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.compare_total_mag

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.conjugate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.copy_abs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.copy_negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.copy_sign

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.exp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.fma

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.from_float

- Kind: method
- Signature: (cls, f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.imag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.is_canonical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.is_finite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.is_infinite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.is_nan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.is_normal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.is_qnan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.is_signed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.is_snan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.is_subnormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.is_zero

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.ln

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.log10

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.logb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.logical_and

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.logical_invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.logical_or

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.logical_xor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.max

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.max_mag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.min

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.min_mag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.next_minus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.next_plus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.next_toward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.normalize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.number_class

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.quantize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.radix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.real

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.remainder_near

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.rotate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.same_quantum

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.scaleb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.shift

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.sqrt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.to_eng_string

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.to_integral

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.to_integral_exact

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Decimal.to_integral_value

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Decimal"
}

### fractions.Fraction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_add", 
    "_denominator", 
    "_div", 
    "_mul", 
    "_numerator", 
    "_operator_fallbacks", 
    "_richcmp", 
    "_sub", 
    "denominator", 
    "from_decimal", 
    "from_float", 
    "limit_denominator", 
    "numerator"
  ], 
  "bases": [
    "numbers.Rational"
  ]
}

### fractions.Fraction._add

- Kind: method
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Fraction"
}

### fractions.Fraction._div

- Kind: method
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Fraction"
}

### fractions.Fraction._mul

- Kind: method
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Fraction"
}

### fractions.Fraction._operator_fallbacks

- Kind: method
- Signature: (monomorphic_operator, fallback_operator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Fraction"
}

### fractions.Fraction._richcmp

- Kind: method
- Signature: (self, other, op)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Fraction"
}

### fractions.Fraction._sub

- Kind: method
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Fraction"
}

### fractions.Fraction.denominator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fractions.Fraction"
}

### fractions.Fraction.from_decimal

- Kind: method
- Signature: (cls, dec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Fraction"
}

### fractions.Fraction.from_float

- Kind: method
- Signature: (cls, f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Fraction"
}

### fractions.Fraction.limit_denominator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fractions.Fraction"
}

### fractions.Fraction.numerator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fractions.Fraction"
}

### fractions.Rational

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "denominator", 
    "numerator"
  ], 
  "bases": [
    "numbers.Real"
  ]
}

### fractions.Rational.denominator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fractions.Rational"
}

### fractions.Rational.numerator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fractions.Rational"
}

### fractions.gcd

- Kind: function
- Signature: (a, b)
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

- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._check_nans (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._cmp (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._compare_check_nans (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._divide (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._fill_logical (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._fix (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._fix_nan (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._iseven (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._isinfinity (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._isinteger (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._islogical (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._isnan (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._ln_exp_bound (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._log10_exp_bound (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._power_exact (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._power_modulo (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._rescale (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._round (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._round_05up (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._round_ceiling (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._round_down (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._round_floor (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._round_half_down (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._round_half_even (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._round_half_up (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal._round_up (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.adjusted (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.as_tuple (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.canonical (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.compare (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.compare_signal (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.compare_total (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.compare_total_mag (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.conjugate (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.copy_abs (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.copy_negate (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.copy_sign (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.exp (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.fma (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.from_float (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.is_canonical (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.is_finite (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.is_infinite (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.is_nan (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.is_normal (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.is_qnan (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.is_signed (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.is_snan (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.is_subnormal (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.is_zero (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.ln (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.log10 (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.logb (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.logical_and (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.logical_invert (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.logical_or (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.logical_xor (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.max (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.max_mag (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.min (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.min_mag (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.next_minus (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.next_plus (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.next_toward (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.normalize (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.number_class (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.quantize (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.radix (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.remainder_near (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.rotate (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.same_quantum (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.scaleb (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.shift (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.sqrt (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.to_eng_string (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.to_integral (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.to_integral_exact (Runtime class dictionary)
- fractions.Decimal — DECLARES_METHOD → fractions.Decimal.to_integral_value (Runtime class dictionary)
- fractions.Decimal — DECLARES_PROPERTY → fractions.Decimal.imag (Runtime property descriptor)
- fractions.Decimal — DECLARES_PROPERTY → fractions.Decimal.real (Runtime property descriptor)
- fractions.Decimal — INHERITS → __builtin__.object (Runtime class __bases__)
- fractions.Fraction — DECLARES_METHOD → fractions.Fraction._add (Runtime class dictionary)
- fractions.Fraction — DECLARES_METHOD → fractions.Fraction._div (Runtime class dictionary)
- fractions.Fraction — DECLARES_METHOD → fractions.Fraction._mul (Runtime class dictionary)
- fractions.Fraction — DECLARES_METHOD → fractions.Fraction._operator_fallbacks (Runtime class dictionary)
- fractions.Fraction — DECLARES_METHOD → fractions.Fraction._richcmp (Runtime class dictionary)
- fractions.Fraction — DECLARES_METHOD → fractions.Fraction._sub (Runtime class dictionary)
- fractions.Fraction — DECLARES_METHOD → fractions.Fraction.from_decimal (Runtime class dictionary)
- fractions.Fraction — DECLARES_METHOD → fractions.Fraction.from_float (Runtime class dictionary)
- fractions.Fraction — DECLARES_METHOD → fractions.Fraction.limit_denominator (Runtime class dictionary)
- fractions.Fraction — DECLARES_PROPERTY → fractions.Fraction.denominator (Runtime property descriptor)
- fractions.Fraction — DECLARES_PROPERTY → fractions.Fraction.numerator (Runtime property descriptor)
- fractions.Fraction — INHERITS → numbers.Rational (Runtime class __bases__)
- fractions.Rational — DECLARES_PROPERTY → fractions.Rational.denominator (Runtime property descriptor)
- fractions.Rational — DECLARES_PROPERTY → fractions.Rational.numerator (Runtime property descriptor)
- fractions.Rational — INHERITS → numbers.Real (Runtime class __bases__)
- fractions — IMPORTS → math (Runtime module namespace reference)
- fractions — IMPORTS → numbers (Runtime module namespace reference)
- fractions — IMPORTS → operator (Runtime module namespace reference)
- fractions — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:30Z | runtime_introspection | Read-only REPL inventory: 98 symbols and 100 relationships.
