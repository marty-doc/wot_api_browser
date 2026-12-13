# tempfile runtime API

- Module: tempfile
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:53Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### tempfile

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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
  "callable": true
}

### tempfile.SpooledTemporaryFile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile"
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
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.isatty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile"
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
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.read

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.readline

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.readlines

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.rollover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.seek

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile"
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
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.truncate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.writelines

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.xreadlines

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile.SpooledTemporaryFile"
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
  "callable": true
}

### tempfile._Random

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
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
  "owner_class": "tempfile._Random"
}

### tempfile._Random.betavariate

- Kind: method
- Signature: (self, alpha, beta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.choice

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.expovariate

- Kind: method
- Signature: (self, lambd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.gammavariate

- Kind: method
- Signature: (self, alpha, beta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.gauss

- Kind: method
- Signature: (self, mu, sigma)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.jumpahead

- Kind: method
- Signature: (self, n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.lognormvariate

- Kind: method
- Signature: (self, mu, sigma)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.normalvariate

- Kind: method
- Signature: (self, mu, sigma)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.paretovariate

- Kind: method
- Signature: (self, alpha)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.randint

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.randrange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.sample

- Kind: method
- Signature: (self, population, k)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.seed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.shuffle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.triangular

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.uniform

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.vonmisesvariate

- Kind: method
- Signature: (self, mu, kappa)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.weibullvariate

- Kind: method
- Signature: (self, alpha, beta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tempfile._Random"
}

### tempfile._RandomNameSequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "tempfile._RandomNameSequence"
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
  "callable": true
}

### tempfile._TemporaryFileWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "callable": true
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
  "callable": true
}

### tempfile._exists

- Kind: function
- Signature: (fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tempfile._get_candidate_names

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tempfile._get_default_tempdir

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tempfile._mkstemp_inner

- Kind: function
- Signature: (dir, pre, suf, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "callable": true
}

### tempfile._stat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lstat(path) -> stat result

Like stat(path), but do not follow symbolic links.

Attributes JSON:
{
  "callable": true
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
  "callable": true
}

### tempfile.gettempprefix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tempfile.mkdtemp

- Kind: function
- Signature: (suffix=, prefix=tmp, dir=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tempfile.mkstemp

- Kind: function
- Signature: (suffix=, prefix=tmp, dir=, text=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tempfile.mktemp

- Kind: function
- Signature: (suffix=, prefix=tmp, dir=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:36:53Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 48 relationships.
