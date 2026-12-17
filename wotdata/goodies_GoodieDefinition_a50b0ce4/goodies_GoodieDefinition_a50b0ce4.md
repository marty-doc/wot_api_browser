# goodies.GoodieDefinition runtime API

- Module: goodies.GoodieDefinition
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:49Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### goodies.GoodieDefinition

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ExpirationCountException", 
    "GOODIE_STATE", 
    "GOODIE_VARIETY", 
    "Goodie", 
    "GoodieDefinition", 
    "OverLimitException", 
    "SoftException", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "time", 
    "viewvalues"
  ]
}

### goodies.GoodieDefinition.ExpirationCountException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### goodies.GoodieDefinition.GOODIE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "USED"
  ], 
  "bases": []
}

### goodies.GoodieDefinition.GOODIE_VARIETY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BOOSTER", 
    "BOOSTER_NAME", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KIT_NAME", 
    "DISCOUNT", 
    "DISCOUNT_LIKE", 
    "DISCOUNT_NAME", 
    "MENTORING_LICENSE", 
    "MENTORING_LICENSE_NAME", 
    "NAME_TO_ID", 
    "RECERTIFICATION_FORM", 
    "RECERTIFICATION_FORM_NAME"
  ], 
  "bases": []
}

### goodies.GoodieDefinition.Goodie

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "counter", 
    "expirations", 
    "finishTime", 
    "isActive", 
    "isEffectFinished", 
    "isExpirable", 
    "isExpired", 
    "splitExpirations", 
    "state", 
    "toPdata", 
    "uid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### goodies.GoodieDefinition.Goodie.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieDefinition.Goodie", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodie.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieDefinition.Goodie.isEffectFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieDefinition.Goodie", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodie.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieDefinition.Goodie.isExpirable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieDefinition.Goodie", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodie.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieDefinition.Goodie.isExpired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieDefinition.Goodie", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodie.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieDefinition.Goodie.splitExpirations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieDefinition.Goodie", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodie.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieDefinition.Goodie.toPdata

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieDefinition.Goodie", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodie.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieDefinition.GoodieDefinition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "apply", 
    "apply_delta", 
    "autostart", 
    "condition", 
    "counter", 
    "createDisabledGoodie", 
    "createGoodie", 
    "enabled", 
    "expireAfter", 
    "isActivatable", 
    "isCountable", 
    "isExpirable", 
    "isPastUseBy", 
    "isTimeLimited", 
    "lifetime", 
    "resource", 
    "roundToEndOfGameDay", 
    "target", 
    "uid", 
    "useby", 
    "value", 
    "variety"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### goodies.GoodieDefinition.GoodieDefinition.apply

- Kind: method
- Signature: (self, resources, applyToZero)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "resources", 
      "applyToZero"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieDefinition.GoodieDefinition.apply_delta

- Kind: method
- Signature: (self, resource, applyToZero)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "resource", 
      "applyToZero"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieDefinition.GoodieDefinition.createDisabledGoodie

- Kind: method
- Signature: (self, counter, expirations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "counter", 
      "expirations"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieDefinition.GoodieDefinition.createGoodie

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "state", 
      "finishTime", 
      "counter", 
      "expirations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieDefinition.GoodieDefinition.isActivatable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieDefinition.GoodieDefinition.isCountable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieDefinition.GoodieDefinition.isExpirable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieDefinition.GoodieDefinition.isPastUseBy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieDefinition.GoodieDefinition.isTimeLimited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieDefinition.OverLimitException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### goodies.GoodieDefinition.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### goodies.GoodieDefinition.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### goodies.GoodieDefinition.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- goodies.GoodieDefinition.ExpirationCountException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- goodies.GoodieDefinition.GoodieDefinition — DECLARES_METHOD → goodies.GoodieDefinition.GoodieDefinition.apply (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition — DECLARES_METHOD → goodies.GoodieDefinition.GoodieDefinition.apply_delta (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition — DECLARES_METHOD → goodies.GoodieDefinition.GoodieDefinition.createDisabledGoodie (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition — DECLARES_METHOD → goodies.GoodieDefinition.GoodieDefinition.createGoodie (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition — DECLARES_METHOD → goodies.GoodieDefinition.GoodieDefinition.isActivatable (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition — DECLARES_METHOD → goodies.GoodieDefinition.GoodieDefinition.isCountable (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition — DECLARES_METHOD → goodies.GoodieDefinition.GoodieDefinition.isExpirable (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition — DECLARES_METHOD → goodies.GoodieDefinition.GoodieDefinition.isPastUseBy (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition — DECLARES_METHOD → goodies.GoodieDefinition.GoodieDefinition.isTimeLimited (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition — INHERITS → __builtin__.object (Runtime class __bases__)
- goodies.GoodieDefinition.Goodie — DECLARES_METHOD → goodies.GoodieDefinition.Goodie.isActive (Runtime class dictionary)
- goodies.GoodieDefinition.Goodie — DECLARES_METHOD → goodies.GoodieDefinition.Goodie.isEffectFinished (Runtime class dictionary)
- goodies.GoodieDefinition.Goodie — DECLARES_METHOD → goodies.GoodieDefinition.Goodie.isExpirable (Runtime class dictionary)
- goodies.GoodieDefinition.Goodie — DECLARES_METHOD → goodies.GoodieDefinition.Goodie.isExpired (Runtime class dictionary)
- goodies.GoodieDefinition.Goodie — DECLARES_METHOD → goodies.GoodieDefinition.Goodie.splitExpirations (Runtime class dictionary)
- goodies.GoodieDefinition.Goodie — DECLARES_METHOD → goodies.GoodieDefinition.Goodie.toPdata (Runtime class dictionary)
- goodies.GoodieDefinition.Goodie — INHERITS → __builtin__.object (Runtime class __bases__)
- goodies.GoodieDefinition.OverLimitException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- goodies.GoodieDefinition.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- goodies.GoodieDefinition — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:49Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 21 relationships.
