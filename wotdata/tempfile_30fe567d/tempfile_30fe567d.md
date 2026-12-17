# tempfile runtime API

- Module: tempfile
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:37Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### tempfile

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "NamedTemporaryFile", 
    "SpooledTemporaryFile", 
    "TMP_MAX", 
    "TemporaryFile", 
    "_Random", 
    "_RandomNameSequence", 
    "_StringIO", 
    "_TemporaryFileWrapper", 
    "_allocate_lock", 
    "_bin_openflags", 
    "_candidate_tempdir_list", 
    "_errno", 
    "_exists", 
    "_get_candidate_names", 
    "_get_default_tempdir", 
    "_io", 
    "_mkstemp_inner", 
    "_name_sequence", 
    "_once_lock", 
    "_os", 
    "_set_cloexec", 
    "_stat", 
    "_text_openflags", 
    "_thread", 
    "gettempdir", 
    "gettempprefix", 
    "mkdtemp", 
    "mkstemp", 
    "mktemp", 
    "tempdir", 
    "template"
  ]
}

### tempfile.NamedTemporaryFile

- Kind: function
- Signature: (mode=w+b, bufsize=-1, suffix=, prefix=tmp, dir=, delete=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "mode", 
      "bufsize", 
      "suffix", 
      "prefix", 
      "dir", 
      "delete"
    ], 
    "code_flags": 67, 
    "defaults": [
      "w+b", 
      "-1", 
      "", 
      "tmp", 
      "", 
      "True"
    ], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.SpooledTemporaryFile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_check", 
    "_rolled", 
    "close", 
    "closed", 
    "fileno", 
    "flush", 
    "isatty", 
    "mode", 
    "name", 
    "next", 
    "read", 
    "readline", 
    "readlines", 
    "rollover", 
    "seek", 
    "softspace", 
    "tell", 
    "truncate", 
    "write", 
    "writelines", 
    "xreadlines"
  ], 
  "bases": []
}

### tempfile.SpooledTemporaryFile._check

- Kind: method
- Signature: (self, file)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "file"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.SpooledTemporaryFile.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.SpooledTemporaryFile.closed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.fileno

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.SpooledTemporaryFile.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.SpooledTemporaryFile.isatty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.SpooledTemporaryFile.mode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.SpooledTemporaryFile.read

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tempfile.SpooledTemporaryFile.readline

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tempfile.SpooledTemporaryFile.readlines

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tempfile.SpooledTemporaryFile.rollover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.SpooledTemporaryFile.seek

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tempfile.SpooledTemporaryFile.softspace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.tell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.SpooledTemporaryFile.truncate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.SpooledTemporaryFile.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.SpooledTemporaryFile.writelines

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.SpooledTemporaryFile.xreadlines

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tempfile.TMP_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### tempfile.TemporaryFile

- Kind: function
- Signature: (mode=w+b, bufsize=-1, suffix=, prefix=tmp, dir=, delete=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "mode", 
      "bufsize", 
      "suffix", 
      "prefix", 
      "dir", 
      "delete"
    ], 
    "code_flags": 67, 
    "defaults": [
      "w+b", 
      "-1", 
      "", 
      "tmp", 
      "", 
      "True"
    ], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile._Random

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

### tempfile._Random._randbelow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.betavariate

- Kind: method
- Signature: (self, alpha, beta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.choice

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.expovariate

- Kind: method
- Signature: (self, lambd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.gammavariate

- Kind: method
- Signature: (self, alpha, beta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.gauss

- Kind: method
- Signature: (self, mu, sigma)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.jumpahead

- Kind: method
- Signature: (self, n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.lognormvariate

- Kind: method
- Signature: (self, mu, sigma)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.normalvariate

- Kind: method
- Signature: (self, mu, sigma)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.paretovariate

- Kind: method
- Signature: (self, alpha)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.randint

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.randrange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.sample

- Kind: method
- Signature: (self, population, k)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.seed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.shuffle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.triangular

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.uniform

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.vonmisesvariate

- Kind: method
- Signature: (self, mu, kappa)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._Random.weibullvariate

- Kind: method
- Signature: (self, alpha, beta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random", 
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

### tempfile._RandomNameSequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "characters", 
    "next", 
    "rng"
  ], 
  "bases": []
}

### tempfile._RandomNameSequence.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._RandomNameSequence", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile._RandomNameSequence.rng

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tempfile._RandomNameSequence"
}

### tempfile._StringIO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

StringIO([s]) -- Return a StringIO-like stream for reading or writing

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "StringIO([s]) -- Return a StringIO-like stream for reading or writing", 
    "kind": "native_callable"
  }
}

### tempfile._TemporaryFileWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": []
}

### tempfile._allocate_lock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

allocate_lock() -> lock object
(allocate() is an obsolete synonym)

Create a new lock object.  See help(LockType) for information about locks.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "allocate_lock() -> lock object\n(allocate() is an obsolete synonym)\n\nCreate a new lock object.  See help(LockType) for information about locks.", 
    "kind": "native_callable"
  }
}

### tempfile._bin_openflags

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### tempfile._candidate_tempdir_list

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile._exists

- Kind: function
- Signature: (fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fn"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile._get_candidate_names

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile._get_default_tempdir

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile._mkstemp_inner

- Kind: function
- Signature: (dir, pre, suf, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "dir", 
      "pre", 
      "suf", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile._name_sequence

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### tempfile._set_cloexec

- Kind: function
- Signature: (fd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fd"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile._stat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lstat(path) -> stat result

Like stat(path), but do not follow symbolic links.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "lstat(path) -> stat result\n\nLike stat(path), but do not follow symbolic links.", 
    "kind": "native_callable"
  }
}

### tempfile._text_openflags

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### tempfile.gettempdir

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.gettempprefix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.mkdtemp

- Kind: function
- Signature: (suffix=, prefix=tmp, dir=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "suffix", 
      "prefix", 
      "dir"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "tmp", 
      ""
    ], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.mkstemp

- Kind: function
- Signature: (suffix=, prefix=tmp, dir=, text=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "suffix", 
      "prefix", 
      "dir", 
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "tmp", 
      "", 
      "False"
    ], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.mktemp

- Kind: function
- Signature: (suffix=, prefix=tmp, dir=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "suffix", 
      "prefix", 
      "dir"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "tmp", 
      ""
    ], 
    "filename": "scripts/common/Lib/tempfile.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tempfile.tempdir

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### tempfile.template

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tempfile.SpooledTemporaryFile — DECLARES_METHOD → tempfile.SpooledTemporaryFile._check (Runtime class dictionary)
- tempfile.SpooledTemporaryFile — DECLARES_METHOD → tempfile.SpooledTemporaryFile.close (Runtime class dictionary)
- tempfile.SpooledTemporaryFile — DECLARES_METHOD → tempfile.SpooledTemporaryFile.fileno (Runtime class dictionary)
- tempfile.SpooledTemporaryFile — DECLARES_METHOD → tempfile.SpooledTemporaryFile.flush (Runtime class dictionary)
- tempfile.SpooledTemporaryFile — DECLARES_METHOD → tempfile.SpooledTemporaryFile.isatty (Runtime class dictionary)
- tempfile.SpooledTemporaryFile — DECLARES_METHOD → tempfile.SpooledTemporaryFile.next (Runtime class dictionary)
- tempfile.SpooledTemporaryFile — DECLARES_METHOD → tempfile.SpooledTemporaryFile.read (Runtime class dictionary)
- tempfile.SpooledTemporaryFile — DECLARES_METHOD → tempfile.SpooledTemporaryFile.readline (Runtime class dictionary)
- tempfile.SpooledTemporaryFile — DECLARES_METHOD → tempfile.SpooledTemporaryFile.readlines (Runtime class dictionary)
- tempfile.SpooledTemporaryFile — DECLARES_METHOD → tempfile.SpooledTemporaryFile.rollover (Runtime class dictionary)
- tempfile.SpooledTemporaryFile — DECLARES_METHOD → tempfile.SpooledTemporaryFile.seek (Runtime class dictionary)
- tempfile.SpooledTemporaryFile — DECLARES_METHOD → tempfile.SpooledTemporaryFile.tell (Runtime class dictionary)
- tempfile.SpooledTemporaryFile — DECLARES_METHOD → tempfile.SpooledTemporaryFile.truncate (Runtime class dictionary)
- tempfile.SpooledTemporaryFile — DECLARES_METHOD → tempfile.SpooledTemporaryFile.write (Runtime class dictionary)
- tempfile.SpooledTemporaryFile — DECLARES_METHOD → tempfile.SpooledTemporaryFile.writelines (Runtime class dictionary)
- tempfile.SpooledTemporaryFile — DECLARES_METHOD → tempfile.SpooledTemporaryFile.xreadlines (Runtime class dictionary)
- tempfile.SpooledTemporaryFile — DECLARES_PROPERTY → tempfile.SpooledTemporaryFile.closed (Runtime property descriptor)
- tempfile.SpooledTemporaryFile — DECLARES_PROPERTY → tempfile.SpooledTemporaryFile.mode (Runtime property descriptor)
- tempfile.SpooledTemporaryFile — DECLARES_PROPERTY → tempfile.SpooledTemporaryFile.name (Runtime property descriptor)
- tempfile.SpooledTemporaryFile — DECLARES_PROPERTY → tempfile.SpooledTemporaryFile.softspace (Runtime property descriptor)
- tempfile._RandomNameSequence — DECLARES_METHOD → tempfile._RandomNameSequence.next (Runtime class dictionary)
- tempfile._RandomNameSequence — DECLARES_PROPERTY → tempfile._RandomNameSequence.rng (Runtime property descriptor)
- tempfile._Random — DECLARES_METHOD → tempfile._Random._randbelow (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.betavariate (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.choice (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.expovariate (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.gammavariate (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.gauss (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.getstate (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.jumpahead (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.lognormvariate (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.normalvariate (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.paretovariate (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.randint (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.randrange (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.sample (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.seed (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.setstate (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.shuffle (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.triangular (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.uniform (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.vonmisesvariate (Runtime class dictionary)
- tempfile._Random — DECLARES_METHOD → tempfile._Random.weibullvariate (Runtime class dictionary)
- tempfile._Random — INHERITS → _random.Random (Runtime class __bases__)
- tempfile — IMPORTS → errno (Runtime module namespace reference)
- tempfile — IMPORTS → io (Runtime module namespace reference)
- tempfile — IMPORTS → os (Runtime module namespace reference)
- tempfile — IMPORTS → thread (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:37Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 48 relationships.
