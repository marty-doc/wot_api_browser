# dict2model.validate runtime API

- Module: dict2model.validate
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:05Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### dict2model.validate

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CumulativeIterableValidationError", 
    "IterableAnyTrue", 
    "IterableOfSequential", 
    "IterableOfUnique", 
    "IterableValidator", 
    "Length", 
    "NoneOf", 
    "OneOf", 
    "Range", 
    "Regexp", 
    "SoftException", 
    "URL", 
    "ValidateIterable", 
    "ValidationError", 
    "ValidationErrorMessage", 
    "Validator", 
    "_IterableAttrValidator", 
    "absolute_import", 
    "prepareValidators", 
    "re", 
    "runValidators", 
    "typing"
  ]
}

### dict2model.validate.CumulativeIterableValidationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "dict2model.exceptions.ValidationError"
  ]
}

### dict2model.validate.IterableAnyTrue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "createStorage"
  ], 
  "bases": [
    "dict2model.validate._IterableAttrValidator"
  ]
}

### dict2model.validate.IterableAnyTrue.createStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.validate.IterableAnyTrue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/validate.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.validate.IterableOfSequential

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_firstValue", 
    "createStorage"
  ], 
  "bases": [
    "dict2model.validate._IterableAttrValidator"
  ]
}

### dict2model.validate.IterableOfSequential.createStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.validate.IterableOfSequential", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/validate.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.validate.IterableOfUnique

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "createStorage"
  ], 
  "bases": [
    "dict2model.validate._IterableAttrValidator"
  ]
}

### dict2model.validate.IterableOfUnique.createStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.validate.IterableOfUnique", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/validate.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.validate.IterableValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "createStorage"
  ], 
  "bases": [
    "dict2model.validate.Validator"
  ]
}

### dict2model.validate.IterableValidator.createStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.validate.IterableValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/validate.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.validate.Length

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_equal", 
    "_formatError", 
    "_messageAll", 
    "_messageEqual", 
    "_messageMax", 
    "_messageMin", 
    "_reprArgs"
  ], 
  "bases": [
    "dict2model.validate.Range"
  ]
}

### dict2model.validate.Length._formatError

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.validate.Length", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/validate.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.validate.Length._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.validate.Length", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/validate.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.validate.NoneOf

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_choices", 
    "_choicesText", 
    "_message", 
    "_reprArgs"
  ], 
  "bases": [
    "dict2model.validate.Validator"
  ]
}

### dict2model.validate.NoneOf._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.validate.NoneOf", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/validate.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.validate.OneOf

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_message"
  ], 
  "bases": [
    "dict2model.validate.NoneOf"
  ]
}

### dict2model.validate.Range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_formatError", 
    "_max", 
    "_messageAll", 
    "_messageMax", 
    "_messageMin", 
    "_min", 
    "_reprArgs"
  ], 
  "bases": [
    "dict2model.validate.Validator"
  ]
}

### dict2model.validate.Range._formatError

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.validate.Range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/validate.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.validate.Range._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.validate.Range", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/validate.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.validate.Regexp

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_message", 
    "_regex", 
    "_reprArgs"
  ], 
  "bases": [
    "dict2model.validate.Validator"
  ]
}

### dict2model.validate.Regexp._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.validate.Regexp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/validate.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.validate.SoftException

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

### dict2model.validate.URL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "RegexMemoizer", 
    "_message", 
    "_regex", 
    "_reprArgs", 
    "_schemes", 
    "relative", 
    "requireTld"
  ], 
  "bases": [
    "dict2model.validate.Validator"
  ]
}

### dict2model.validate.URL._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.validate.URL", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/validate.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.validate.ValidateIterable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_storageCreator", 
    "_validators"
  ], 
  "bases": [
    "dict2model.validate.Validator"
  ]
}

### dict2model.validate.ValidationError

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

### dict2model.validate.ValidationErrorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_data", 
    "_indicator", 
    "_str", 
    "data"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dict2model.validate.ValidationErrorMessage.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.validate.ValidationErrorMessage"
}

### dict2model.validate.Validator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_reprArgs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dict2model.validate.Validator._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.validate.Validator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/validate.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.validate._IterableAttrValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_attrName", 
    "getValue"
  ], 
  "bases": [
    "dict2model.validate.IterableValidator"
  ]
}

### dict2model.validate._IterableAttrValidator.getValue

- Kind: method
- Signature: (self, incoming)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.validate._IterableAttrValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/validate.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.validate.prepareValidators

- Kind: function
- Signature: (validators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "validators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/validate.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.validate.runValidators

- Kind: function
- Signature: (validations, toValidate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "validations", 
      "toValidate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/validate.py", 
    "first_line": 34, 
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

- dict2model.validate.CumulativeIterableValidationError — INHERITS → dict2model.exceptions.ValidationError (Runtime class __bases__)
- dict2model.validate.IterableAnyTrue — DECLARES_METHOD → dict2model.validate.IterableAnyTrue.createStorage (Runtime class dictionary)
- dict2model.validate.IterableAnyTrue — INHERITS → dict2model.validate._IterableAttrValidator (Runtime class __bases__)
- dict2model.validate.IterableOfSequential — DECLARES_METHOD → dict2model.validate.IterableOfSequential.createStorage (Runtime class dictionary)
- dict2model.validate.IterableOfSequential — INHERITS → dict2model.validate._IterableAttrValidator (Runtime class __bases__)
- dict2model.validate.IterableOfUnique — DECLARES_METHOD → dict2model.validate.IterableOfUnique.createStorage (Runtime class dictionary)
- dict2model.validate.IterableOfUnique — INHERITS → dict2model.validate._IterableAttrValidator (Runtime class __bases__)
- dict2model.validate.IterableValidator — DECLARES_METHOD → dict2model.validate.IterableValidator.createStorage (Runtime class dictionary)
- dict2model.validate.IterableValidator — INHERITS → dict2model.validate.Validator (Runtime class __bases__)
- dict2model.validate.Length — DECLARES_METHOD → dict2model.validate.Length._formatError (Runtime class dictionary)
- dict2model.validate.Length — DECLARES_METHOD → dict2model.validate.Length._reprArgs (Runtime class dictionary)
- dict2model.validate.Length — INHERITS → dict2model.validate.Range (Runtime class __bases__)
- dict2model.validate.NoneOf — DECLARES_METHOD → dict2model.validate.NoneOf._reprArgs (Runtime class dictionary)
- dict2model.validate.NoneOf — INHERITS → dict2model.validate.Validator (Runtime class __bases__)
- dict2model.validate.OneOf — INHERITS → dict2model.validate.NoneOf (Runtime class __bases__)
- dict2model.validate.Range — DECLARES_METHOD → dict2model.validate.Range._formatError (Runtime class dictionary)
- dict2model.validate.Range — DECLARES_METHOD → dict2model.validate.Range._reprArgs (Runtime class dictionary)
- dict2model.validate.Range — INHERITS → dict2model.validate.Validator (Runtime class __bases__)
- dict2model.validate.Regexp — DECLARES_METHOD → dict2model.validate.Regexp._reprArgs (Runtime class dictionary)
- dict2model.validate.Regexp — INHERITS → dict2model.validate.Validator (Runtime class __bases__)
- dict2model.validate.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- dict2model.validate.URL — DECLARES_METHOD → dict2model.validate.URL._reprArgs (Runtime class dictionary)
- dict2model.validate.URL — INHERITS → dict2model.validate.Validator (Runtime class __bases__)
- dict2model.validate.ValidateIterable — INHERITS → dict2model.validate.Validator (Runtime class __bases__)
- dict2model.validate.ValidationErrorMessage — DECLARES_PROPERTY → dict2model.validate.ValidationErrorMessage.data (Runtime property descriptor)
- dict2model.validate.ValidationErrorMessage — INHERITS → __builtin__.object (Runtime class __bases__)
- dict2model.validate.ValidationError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- dict2model.validate.Validator — DECLARES_METHOD → dict2model.validate.Validator._reprArgs (Runtime class dictionary)
- dict2model.validate.Validator — INHERITS → __builtin__.object (Runtime class __bases__)
- dict2model.validate._IterableAttrValidator — DECLARES_METHOD → dict2model.validate._IterableAttrValidator.getValue (Runtime class dictionary)
- dict2model.validate._IterableAttrValidator — INHERITS → dict2model.validate.IterableValidator (Runtime class __bases__)
- dict2model.validate — IMPORTS → re (Runtime module namespace reference)
- dict2model.validate — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:05Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 33 relationships.
