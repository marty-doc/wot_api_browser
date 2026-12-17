# random runtime API

- Module: random
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:41Z
- Symbols: 85
- Resources: 0

## Runtime symbols

### random

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "BPF", 
    "LOG4", 
    "NV_MAGICCONST", 
    "RECIP_BPF", 
    "Random", 
    "SG_MAGICCONST", 
    "SystemRandom", 
    "TWOPI", 
    "WichmannHill", 
    "_BuiltinMethodType", 
    "_MethodType", 
    "_acos", 
    "_ceil", 
    "_cos", 
    "_e", 
    "_exp", 
    "_hashlib", 
    "_hexlify", 
    "_inst", 
    "_log", 
    "_pi", 
    "_random", 
    "_sin", 
    "_sqrt", 
    "_test", 
    "_test_generator", 
    "_urandom", 
    "_warn", 
    "betavariate", 
    "choice", 
    "division", 
    "expovariate", 
    "gammavariate", 
    "gauss", 
    "getrandbits", 
    "getstate", 
    "jumpahead", 
    "lognormvariate", 
    "normalvariate", 
    "paretovariate", 
    "randint", 
    "random", 
    "randrange", 
    "sample", 
    "seed", 
    "setstate", 
    "shuffle", 
    "triangular", 
    "uniform", 
    "vonmisesvariate", 
    "weibullvariate"
  ]
}

### random.BPF

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### random.LOG4

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### random.NV_MAGICCONST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### random.RECIP_BPF

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### random.Random

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "VERSION", 
    "_randbelow", 
    "betavariate", 
    "choice", 
    "expovariate", 
    "gammavariate", 
    "gauss", 
    "getstate", 
    "jumpahead", 
    "lognormvariate", 
    "normalvariate", 
    "paretovariate", 
    "randint", 
    "randrange", 
    "sample", 
    "seed", 
    "setstate", 
    "shuffle", 
    "triangular", 
    "uniform", 
    "vonmisesvariate", 
    "weibullvariate"
  ], 
  "bases": [
    "_random.Random"
  ]
}

### random.Random._randbelow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "n", 
      "_log", 
      "_int", 
      "_maxwidth", 
      "_Method", 
      "_BuiltinMethod"
    ], 
    "code_flags": 8259, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.long>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.betavariate

- Kind: method
- Signature: (self, alpha, beta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alpha", 
      "beta"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.choice

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seq"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.expovariate

- Kind: method
- Signature: (self, lambd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lambd"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.gammavariate

- Kind: method
- Signature: (self, alpha, beta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alpha", 
      "beta"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.gauss

- Kind: method
- Signature: (self, mu, sigma)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mu", 
      "sigma"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.jumpahead

- Kind: method
- Signature: (self, n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "n"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.lognormvariate

- Kind: method
- Signature: (self, mu, sigma)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mu", 
      "sigma"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.normalvariate

- Kind: method
- Signature: (self, mu, sigma)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mu", 
      "sigma"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.paretovariate

- Kind: method
- Signature: (self, alpha)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alpha"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.randint

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.randrange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "start", 
      "stop", 
      "step", 
      "_int", 
      "_maxwidth"
    ], 
    "code_flags": 8259, 
    "defaults": [
      "", 
      "1", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.sample

- Kind: method
- Signature: (self, population, k)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "population", 
      "k"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.seed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 8259, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.shuffle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "random"
    ], 
    "code_flags": 8259, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.triangular

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "low", 
      "high", 
      "mode"
    ], 
    "code_flags": 8259, 
    "defaults": [
      "0.0", 
      "1.0", 
      ""
    ], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.uniform

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.vonmisesvariate

- Kind: method
- Signature: (self, mu, kappa)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mu", 
      "kappa"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.Random.weibullvariate

- Kind: method
- Signature: (self, alpha, beta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.Random", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alpha", 
      "beta"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.SG_MAGICCONST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### random.SystemRandom

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_notimplemented", 
    "_stub", 
    "getrandbits", 
    "getstate", 
    "jumpahead", 
    "random", 
    "seed", 
    "setstate"
  ], 
  "bases": [
    "random.Random"
  ]
}

### random.SystemRandom._notimplemented

- Kind: method
- Signature: (self, *args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.SystemRandom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 8271, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### random.SystemRandom._stub

- Kind: method
- Signature: (self, *args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.SystemRandom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 8271, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### random.SystemRandom.getrandbits

- Kind: method
- Signature: (self, k)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.SystemRandom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "k"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.SystemRandom.getstate

- Kind: method
- Signature: (self, *args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.SystemRandom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 8271, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### random.SystemRandom.jumpahead

- Kind: method
- Signature: (self, *args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.SystemRandom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 8271, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### random.SystemRandom.random

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.SystemRandom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.SystemRandom.seed

- Kind: method
- Signature: (self, *args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.SystemRandom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 8271, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### random.SystemRandom.setstate

- Kind: method
- Signature: (self, *args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.SystemRandom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 8271, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### random.TWOPI

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### random.WichmannHill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "VERSION", 
    "_WichmannHill__whseed", 
    "getstate", 
    "jumpahead", 
    "random", 
    "seed", 
    "setstate", 
    "whseed"
  ], 
  "bases": [
    "random.Random"
  ]
}

### random.WichmannHill._WichmannHill__whseed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.WichmannHill", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "z"
    ], 
    "code_flags": 8259, 
    "defaults": [
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.WichmannHill.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.WichmannHill", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.WichmannHill.jumpahead

- Kind: method
- Signature: (self, n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.WichmannHill", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "n"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.WichmannHill.random

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.WichmannHill", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.WichmannHill.seed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.WichmannHill", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 8259, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.WichmannHill.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.WichmannHill", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.WichmannHill.whseed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random.WichmannHill", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 8259, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random._BuiltinMethodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

<attribute '__doc__' of 'builtin_function_or_method' objects>

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### random._MethodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

instancemethod(function, instance, class)

Create an instance method object.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "im_class", 
    "im_func", 
    "im_self"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### random._acos

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

acos(x)

Return the arc cosine (measured in radians) of x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "acos(x)\n\nReturn the arc cosine (measured in radians) of x.", 
    "kind": "native_callable"
  }
}

### random._ceil

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ceil(x)\n\nReturn the ceiling of x as a float.\nThis is the smallest integral value >= x.", 
    "kind": "native_callable"
  }
}

### random._cos

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cos(x)

Return the cosine of x (measured in radians).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "cos(x)\n\nReturn the cosine of x (measured in radians).", 
    "kind": "native_callable"
  }
}

### random._e

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### random._exp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

exp(x)

Return e raised to the power of x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "exp(x)\n\nReturn e raised to the power of x.", 
    "kind": "native_callable"
  }
}

### random._hexlify

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

b2a_hex(data) -> s; Hexadecimal representation of binary data.

This function is also available as "hexlify()".

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "b2a_hex(data) -> s; Hexadecimal representation of binary data.\n\nThis function is also available as \"hexlify()\".", 
    "kind": "native_callable"
  }
}

### random._inst

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "gauss_next", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "random.Random"
}

### random._log

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

log(x[, base])

Return the logarithm of x to the given base.
If the base not specified, returns the natural logarithm (base e) of x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "log(x[, base])\n\nReturn the logarithm of x to the given base.\nIf the base not specified, returns the natural logarithm (base e) of x.", 
    "kind": "native_callable"
  }
}

### random._pi

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### random._sin

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sin(x)

Return the sine of x (measured in radians).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "sin(x)\n\nReturn the sine of x (measured in radians).", 
    "kind": "native_callable"
  }
}

### random._sqrt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sqrt(x)

Return the square root of x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "sqrt(x)\n\nReturn the square root of x.", 
    "kind": "native_callable"
  }
}

### random._test

- Kind: function
- Signature: (N=2000)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "N"
    ], 
    "code_flags": 8259, 
    "defaults": [
      "2000"
    ], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random._test_generator

- Kind: function
- Signature: (n, func, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "n", 
      "func", 
      "args"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random._urandom

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

urandom(n) -> str

Return n random bytes suitable for cryptographic use.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "urandom(n) -> str\n\nReturn n random bytes suitable for cryptographic use.", 
    "kind": "native_callable"
  }
}

### random._warn

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Issue a warning, or maybe ignore it or raise an exception.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Issue a warning, or maybe ignore it or raise an exception.", 
    "kind": "native_callable"
  }
}

### random.betavariate

- Kind: function
- Signature: (self, alpha, beta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alpha", 
      "beta"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.choice

- Kind: function
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seq"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.expovariate

- Kind: function
- Signature: (self, lambd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lambd"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.gammavariate

- Kind: function
- Signature: (self, alpha, beta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alpha", 
      "beta"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.gauss

- Kind: function
- Signature: (self, mu, sigma)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mu", 
      "sigma"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.getrandbits

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getrandbits(k) -> x.  Generates a long int with k random bits.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getrandbits(k) -> x.  Generates a long int with k random bits.", 
    "kind": "native_callable"
  }
}

### random.getstate

- Kind: function
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.jumpahead

- Kind: function
- Signature: (self, n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "n"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.lognormvariate

- Kind: function
- Signature: (self, mu, sigma)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mu", 
      "sigma"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.normalvariate

- Kind: function
- Signature: (self, mu, sigma)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mu", 
      "sigma"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.paretovariate

- Kind: function
- Signature: (self, alpha)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alpha"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.randint

- Kind: function
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.random

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

random() -> x in the interval [0, 1).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "random() -> x in the interval [0, 1).", 
    "kind": "native_callable"
  }
}

### random.randrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "start", 
      "stop", 
      "step", 
      "_int", 
      "_maxwidth"
    ], 
    "code_flags": 8259, 
    "defaults": [
      "", 
      "1", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.sample

- Kind: function
- Signature: (self, population, k)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "population", 
      "k"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.seed

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 8259, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.setstate

- Kind: function
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.shuffle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "random"
    ], 
    "code_flags": 8259, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.triangular

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "low", 
      "high", 
      "mode"
    ], 
    "code_flags": 8259, 
    "defaults": [
      "0.0", 
      "1.0", 
      ""
    ], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.uniform

- Kind: function
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.vonmisesvariate

- Kind: function
- Signature: (self, mu, kappa)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mu", 
      "kappa"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### random.weibullvariate

- Kind: function
- Signature: (self, alpha, beta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alpha", 
      "beta"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 644, 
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

- random.Random — DECLARES_METHOD → random.Random._randbelow (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.betavariate (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.choice (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.expovariate (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.gammavariate (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.gauss (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.getstate (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.jumpahead (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.lognormvariate (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.normalvariate (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.paretovariate (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.randint (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.randrange (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.sample (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.seed (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.setstate (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.shuffle (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.triangular (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.uniform (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.vonmisesvariate (Runtime class dictionary)
- random.Random — DECLARES_METHOD → random.Random.weibullvariate (Runtime class dictionary)
- random.Random — INHERITS → _random.Random (Runtime class __bases__)
- random.SystemRandom — DECLARES_METHOD → random.SystemRandom._notimplemented (Runtime class dictionary)
- random.SystemRandom — DECLARES_METHOD → random.SystemRandom._stub (Runtime class dictionary)
- random.SystemRandom — DECLARES_METHOD → random.SystemRandom.getrandbits (Runtime class dictionary)
- random.SystemRandom — DECLARES_METHOD → random.SystemRandom.getstate (Runtime class dictionary)
- random.SystemRandom — DECLARES_METHOD → random.SystemRandom.jumpahead (Runtime class dictionary)
- random.SystemRandom — DECLARES_METHOD → random.SystemRandom.random (Runtime class dictionary)
- random.SystemRandom — DECLARES_METHOD → random.SystemRandom.seed (Runtime class dictionary)
- random.SystemRandom — DECLARES_METHOD → random.SystemRandom.setstate (Runtime class dictionary)
- random.SystemRandom — INHERITS → random.Random (Runtime class __bases__)
- random.WichmannHill — DECLARES_METHOD → random.WichmannHill._WichmannHill__whseed (Runtime class dictionary)
- random.WichmannHill — DECLARES_METHOD → random.WichmannHill.getstate (Runtime class dictionary)
- random.WichmannHill — DECLARES_METHOD → random.WichmannHill.jumpahead (Runtime class dictionary)
- random.WichmannHill — DECLARES_METHOD → random.WichmannHill.random (Runtime class dictionary)
- random.WichmannHill — DECLARES_METHOD → random.WichmannHill.seed (Runtime class dictionary)
- random.WichmannHill — DECLARES_METHOD → random.WichmannHill.setstate (Runtime class dictionary)
- random.WichmannHill — DECLARES_METHOD → random.WichmannHill.whseed (Runtime class dictionary)
- random.WichmannHill — INHERITS → random.Random (Runtime class __bases__)
- random._BuiltinMethodType — INHERITS → __builtin__.object (Runtime class __bases__)
- random._MethodType — INHERITS → __builtin__.object (Runtime class __bases__)
- random — EXPOSES_RUNTIME_INSTANCE → random.Random (Instance found in module global namespace)
- random — IMPORTS → _random (Runtime module namespace reference)
- random — IMPORTS → hashlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:41Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 44 relationships.
