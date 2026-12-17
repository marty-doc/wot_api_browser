# gui.shared.utils.backoff runtime API

- Module: gui.shared.utils.backoff
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:08Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.shared.utils.backoff

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AbstractBackoff", 
    "ExpBackoff", 
    "ModBackoff", 
    "RandomBackoff", 
    "absolute_import", 
    "random"
  ]
}

### gui.shared.utils.backoff.AbstractBackoff

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addRandom", 
    "calcDelay", 
    "getMaxTime", 
    "getMinTime", 
    "getModifier", 
    "getRandFactor", 
    "getTries", 
    "nextDelay", 
    "normalize", 
    "reset", 
    "setMaxTime", 
    "setMinTime", 
    "setModifier", 
    "setRandFactor", 
    "shift"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.backoff.AbstractBackoff.addRandom

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.AbstractBackoff", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.AbstractBackoff.calcDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.AbstractBackoff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.AbstractBackoff.getMaxTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.AbstractBackoff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.AbstractBackoff.getMinTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.AbstractBackoff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.AbstractBackoff.getModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.AbstractBackoff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.AbstractBackoff.getRandFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.AbstractBackoff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.AbstractBackoff.getTries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.AbstractBackoff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.AbstractBackoff.nextDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.AbstractBackoff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.AbstractBackoff.normalize

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.AbstractBackoff", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.AbstractBackoff.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.AbstractBackoff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.AbstractBackoff.setMaxTime

- Kind: method
- Signature: (self, maxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.AbstractBackoff", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "maxTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.AbstractBackoff.setMinTime

- Kind: method
- Signature: (self, minTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.AbstractBackoff", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "minTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.AbstractBackoff.setModifier

- Kind: method
- Signature: (self, modifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.AbstractBackoff", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.AbstractBackoff.setRandFactor

- Kind: method
- Signature: (self, randFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.AbstractBackoff", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "randFactor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.AbstractBackoff.shift

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.AbstractBackoff", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.ExpBackoff

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "addRandom", 
    "calcDelay"
  ], 
  "bases": [
    "gui.shared.utils.backoff.AbstractBackoff"
  ]
}

### gui.shared.utils.backoff.ExpBackoff.addRandom

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.ExpBackoff", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.ExpBackoff.calcDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.ExpBackoff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.ModBackoff

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "addRandom", 
    "calcDelay"
  ], 
  "bases": [
    "gui.shared.utils.backoff.AbstractBackoff"
  ]
}

### gui.shared.utils.backoff.ModBackoff.addRandom

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.ModBackoff", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.ModBackoff.calcDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.ModBackoff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.RandomBackoff

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addRandom", 
    "calcDelay", 
    "normalize"
  ], 
  "bases": [
    "gui.shared.utils.backoff.AbstractBackoff"
  ]
}

### gui.shared.utils.backoff.RandomBackoff.addRandom

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.RandomBackoff", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.RandomBackoff.calcDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.RandomBackoff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.backoff.RandomBackoff.normalize

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.backoff.RandomBackoff", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/backoff.py", 
    "first_line": 142, 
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

- gui.shared.utils.backoff.AbstractBackoff — DECLARES_METHOD → gui.shared.utils.backoff.AbstractBackoff.addRandom (Runtime class dictionary)
- gui.shared.utils.backoff.AbstractBackoff — DECLARES_METHOD → gui.shared.utils.backoff.AbstractBackoff.calcDelay (Runtime class dictionary)
- gui.shared.utils.backoff.AbstractBackoff — DECLARES_METHOD → gui.shared.utils.backoff.AbstractBackoff.getMaxTime (Runtime class dictionary)
- gui.shared.utils.backoff.AbstractBackoff — DECLARES_METHOD → gui.shared.utils.backoff.AbstractBackoff.getMinTime (Runtime class dictionary)
- gui.shared.utils.backoff.AbstractBackoff — DECLARES_METHOD → gui.shared.utils.backoff.AbstractBackoff.getModifier (Runtime class dictionary)
- gui.shared.utils.backoff.AbstractBackoff — DECLARES_METHOD → gui.shared.utils.backoff.AbstractBackoff.getRandFactor (Runtime class dictionary)
- gui.shared.utils.backoff.AbstractBackoff — DECLARES_METHOD → gui.shared.utils.backoff.AbstractBackoff.getTries (Runtime class dictionary)
- gui.shared.utils.backoff.AbstractBackoff — DECLARES_METHOD → gui.shared.utils.backoff.AbstractBackoff.nextDelay (Runtime class dictionary)
- gui.shared.utils.backoff.AbstractBackoff — DECLARES_METHOD → gui.shared.utils.backoff.AbstractBackoff.normalize (Runtime class dictionary)
- gui.shared.utils.backoff.AbstractBackoff — DECLARES_METHOD → gui.shared.utils.backoff.AbstractBackoff.reset (Runtime class dictionary)
- gui.shared.utils.backoff.AbstractBackoff — DECLARES_METHOD → gui.shared.utils.backoff.AbstractBackoff.setMaxTime (Runtime class dictionary)
- gui.shared.utils.backoff.AbstractBackoff — DECLARES_METHOD → gui.shared.utils.backoff.AbstractBackoff.setMinTime (Runtime class dictionary)
- gui.shared.utils.backoff.AbstractBackoff — DECLARES_METHOD → gui.shared.utils.backoff.AbstractBackoff.setModifier (Runtime class dictionary)
- gui.shared.utils.backoff.AbstractBackoff — DECLARES_METHOD → gui.shared.utils.backoff.AbstractBackoff.setRandFactor (Runtime class dictionary)
- gui.shared.utils.backoff.AbstractBackoff — DECLARES_METHOD → gui.shared.utils.backoff.AbstractBackoff.shift (Runtime class dictionary)
- gui.shared.utils.backoff.AbstractBackoff — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.backoff.ExpBackoff — DECLARES_METHOD → gui.shared.utils.backoff.ExpBackoff.addRandom (Runtime class dictionary)
- gui.shared.utils.backoff.ExpBackoff — DECLARES_METHOD → gui.shared.utils.backoff.ExpBackoff.calcDelay (Runtime class dictionary)
- gui.shared.utils.backoff.ExpBackoff — INHERITS → gui.shared.utils.backoff.AbstractBackoff (Runtime class __bases__)
- gui.shared.utils.backoff.ModBackoff — DECLARES_METHOD → gui.shared.utils.backoff.ModBackoff.addRandom (Runtime class dictionary)
- gui.shared.utils.backoff.ModBackoff — DECLARES_METHOD → gui.shared.utils.backoff.ModBackoff.calcDelay (Runtime class dictionary)
- gui.shared.utils.backoff.ModBackoff — INHERITS → gui.shared.utils.backoff.AbstractBackoff (Runtime class __bases__)
- gui.shared.utils.backoff.RandomBackoff — DECLARES_METHOD → gui.shared.utils.backoff.RandomBackoff.addRandom (Runtime class dictionary)
- gui.shared.utils.backoff.RandomBackoff — DECLARES_METHOD → gui.shared.utils.backoff.RandomBackoff.calcDelay (Runtime class dictionary)
- gui.shared.utils.backoff.RandomBackoff — DECLARES_METHOD → gui.shared.utils.backoff.RandomBackoff.normalize (Runtime class dictionary)
- gui.shared.utils.backoff.RandomBackoff — INHERITS → gui.shared.utils.backoff.AbstractBackoff (Runtime class __bases__)
- gui.shared.utils.backoff — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:08Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 27 relationships.
