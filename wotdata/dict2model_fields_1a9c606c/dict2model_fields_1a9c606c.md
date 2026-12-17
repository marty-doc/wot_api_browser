# dict2model.fields runtime API

- Module: dict2model.fields
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:04Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### dict2model.fields

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "AccessDeniedField", 
    "AccessToFieldDeniedError", 
    "Boolean", 
    "DateTime", 
    "Dict", 
    "Field", 
    "Float", 
    "HexColorCode", 
    "IntEnum", 
    "Integer", 
    "List", 
    "ListFromString", 
    "Math", 
    "Nested", 
    "NonEmptyString", 
    "Number", 
    "SoftException", 
    "StrEnum", 
    "StrictEnum", 
    "String", 
    "UniCapList", 
    "Url", 
    "ValidationError", 
    "ValidationErrorMessage", 
    "Vector2", 
    "Vector3", 
    "Vector4", 
    "absolute_import", 
    "datetime", 
    "enum", 
    "typing", 
    "utils", 
    "validate", 
    "viewitems"
  ]
}

### dict2model.fields.AccessDeniedField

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

### dict2model.fields.AccessToFieldDeniedError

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

### dict2model.fields.Boolean

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_falseValues", 
    "_serialize", 
    "_trueValues"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

### dict2model.fields.Boolean._convert

- Kind: method
- Signature: (self, incoming)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Boolean", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.fields.Boolean._deserialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Boolean", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.Boolean._serialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Boolean", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.DateTime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_deserialize", 
    "_localtime", 
    "_serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

### dict2model.fields.DateTime._deserialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.DateTime", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.DateTime._serialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.DateTime", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_keyFieldOrSchema", 
    "_serialize", 
    "_valueFieldOrSchema"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

### dict2model.fields.Dict._convert

- Kind: method
- Signature: (self, incoming, skipValidation, keyConverter, valueConverter, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Dict", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation", 
      "keyConverter", 
      "valueConverter"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.Dict._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Dict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.Dict._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Dict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_deserialize", 
    "_deserializedValidators", 
    "_serialize", 
    "_serializedValidators", 
    "default", 
    "deserialize", 
    "filterParams", 
    "required", 
    "serialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dict2model.fields.Field._deserialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Field", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.Field._serialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Field", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.Field.deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Field", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.Field.serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Field", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.Float

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "numberType"
  ], 
  "bases": [
    "dict2model.fields.Number"
  ]
}

### dict2model.fields.HexColorCode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "COLOR_CODE_RE"
  ], 
  "bases": [
    "dict2model.fields.String"
  ]
}

### dict2model.fields.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "dict2model.fields.StrictEnum"
  ]
}

### dict2model.fields.IntEnum._convert

- Kind: method
- Signature: (self, incoming)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.IntEnum", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.fields.Integer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "numberType"
  ], 
  "bases": [
    "dict2model.fields.Number"
  ]
}

### dict2model.fields.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_fieldOrSchema", 
    "_serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

### dict2model.fields.List._convert

- Kind: method
- Signature: (self, incoming, skipValidation, converter, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.List", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation", 
      "converter"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.List._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.List", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.List._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.List", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.ListFromString

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_delimiter", 
    "_deserialize", 
    "_listOfFields", 
    "_serialize", 
    "_splitString", 
    "_stringField"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

### dict2model.fields.ListFromString._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.ListFromString", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.ListFromString._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.ListFromString", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.ListFromString._splitString

- Kind: method
- Signature: (self, string)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.ListFromString", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "string"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.fields.Nested

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_deserialize", 
    "_schema", 
    "_serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

### dict2model.fields.Nested._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Nested", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.Nested._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Nested", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.NonEmptyString

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "dict2model.fields.String"
  ]
}

### dict2model.fields.Number

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_serialize", 
    "_serializeAsString", 
    "_toString", 
    "numberType", 
    "serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

### dict2model.fields.Number._convert

- Kind: method
- Signature: (self, incoming)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Number", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.fields.Number._deserialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Number", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.Number._serialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Number", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.Number._toString

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Number", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.fields.Number.serialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Number", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.SoftException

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

### dict2model.fields.StrEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "dict2model.fields.StrictEnum"
  ]
}

### dict2model.fields.StrEnum._convert

- Kind: method
- Signature: (self, incoming)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.StrEnum", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.fields.StrictEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_enumClass", 
    "_serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

### dict2model.fields.StrictEnum._convert

- Kind: method
- Signature: (self, incoming)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.StrictEnum", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.fields.StrictEnum._deserialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.StrictEnum", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.StrictEnum._serialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.StrictEnum", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.String

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

### dict2model.fields.String._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.String", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.fields.String._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.String", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.String._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.String", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.UniCapList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "dict2model.fields.List"
  ]
}

### dict2model.fields.UniCapList._convert

- Kind: method
- Signature: (self, incoming, skipValidation, converter, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.UniCapList", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation", 
      "converter"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.Url

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_relative"
  ], 
  "bases": [
    "dict2model.fields.String"
  ]
}

### dict2model.fields.ValidationError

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

### dict2model.fields.ValidationErrorMessage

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

### dict2model.fields.ValidationErrorMessage.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.fields.ValidationErrorMessage"
}

### dict2model.fields.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_serialize", 
    "_vectorClass", 
    "_zeroVector", 
    "deserialize"
  ], 
  "bases": [
    "dict2model.fields.ListFromString"
  ]
}

### dict2model.fields.Vector2._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Vector2", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.Vector2.deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.fields.Vector2", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.fields.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_vectorClass", 
    "_zeroVector"
  ], 
  "bases": [
    "dict2model.fields.Vector2"
  ]
}

### dict2model.fields.Vector4

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_vectorClass", 
    "_zeroVector"
  ], 
  "bases": [
    "dict2model.fields.Vector2"
  ]
}

### dict2model.fields.datetime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.


Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

### dict2model.fields.viewitems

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
    "first_line": 272, 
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

- dict2model.fields.AccessDeniedField — INHERITS → __builtin__.object (Runtime class __bases__)
- dict2model.fields.AccessToFieldDeniedError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- dict2model.fields.Boolean — DECLARES_METHOD → dict2model.fields.Boolean._convert (Runtime class dictionary)
- dict2model.fields.Boolean — DECLARES_METHOD → dict2model.fields.Boolean._deserialize (Runtime class dictionary)
- dict2model.fields.Boolean — DECLARES_METHOD → dict2model.fields.Boolean._serialize (Runtime class dictionary)
- dict2model.fields.Boolean — INHERITS → dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.DateTime — DECLARES_METHOD → dict2model.fields.DateTime._deserialize (Runtime class dictionary)
- dict2model.fields.DateTime — DECLARES_METHOD → dict2model.fields.DateTime._serialize (Runtime class dictionary)
- dict2model.fields.DateTime — INHERITS → dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.Dict — DECLARES_METHOD → dict2model.fields.Dict._convert (Runtime class dictionary)
- dict2model.fields.Dict — DECLARES_METHOD → dict2model.fields.Dict._deserialize (Runtime class dictionary)
- dict2model.fields.Dict — DECLARES_METHOD → dict2model.fields.Dict._serialize (Runtime class dictionary)
- dict2model.fields.Dict — INHERITS → dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.Field — DECLARES_METHOD → dict2model.fields.Field._deserialize (Runtime class dictionary)
- dict2model.fields.Field — DECLARES_METHOD → dict2model.fields.Field._serialize (Runtime class dictionary)
- dict2model.fields.Field — DECLARES_METHOD → dict2model.fields.Field.deserialize (Runtime class dictionary)
- dict2model.fields.Field — DECLARES_METHOD → dict2model.fields.Field.serialize (Runtime class dictionary)
- dict2model.fields.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- dict2model.fields.Float — INHERITS → dict2model.fields.Number (Runtime class __bases__)
- dict2model.fields.HexColorCode — INHERITS → dict2model.fields.String (Runtime class __bases__)
- dict2model.fields.IntEnum — DECLARES_METHOD → dict2model.fields.IntEnum._convert (Runtime class dictionary)
- dict2model.fields.IntEnum — INHERITS → dict2model.fields.StrictEnum (Runtime class __bases__)
- dict2model.fields.Integer — INHERITS → dict2model.fields.Number (Runtime class __bases__)
- dict2model.fields.ListFromString — DECLARES_METHOD → dict2model.fields.ListFromString._deserialize (Runtime class dictionary)
- dict2model.fields.ListFromString — DECLARES_METHOD → dict2model.fields.ListFromString._serialize (Runtime class dictionary)
- dict2model.fields.ListFromString — DECLARES_METHOD → dict2model.fields.ListFromString._splitString (Runtime class dictionary)
- dict2model.fields.ListFromString — INHERITS → dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.List — DECLARES_METHOD → dict2model.fields.List._convert (Runtime class dictionary)
- dict2model.fields.List — DECLARES_METHOD → dict2model.fields.List._deserialize (Runtime class dictionary)
- dict2model.fields.List — DECLARES_METHOD → dict2model.fields.List._serialize (Runtime class dictionary)
- dict2model.fields.List — INHERITS → dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.Nested — DECLARES_METHOD → dict2model.fields.Nested._deserialize (Runtime class dictionary)
- dict2model.fields.Nested — DECLARES_METHOD → dict2model.fields.Nested._serialize (Runtime class dictionary)
- dict2model.fields.Nested — INHERITS → dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.NonEmptyString — INHERITS → dict2model.fields.String (Runtime class __bases__)
- dict2model.fields.Number — DECLARES_METHOD → dict2model.fields.Number._convert (Runtime class dictionary)
- dict2model.fields.Number — DECLARES_METHOD → dict2model.fields.Number._deserialize (Runtime class dictionary)
- dict2model.fields.Number — DECLARES_METHOD → dict2model.fields.Number._serialize (Runtime class dictionary)
- dict2model.fields.Number — DECLARES_METHOD → dict2model.fields.Number._toString (Runtime class dictionary)
- dict2model.fields.Number — DECLARES_METHOD → dict2model.fields.Number.serialize (Runtime class dictionary)
- dict2model.fields.Number — INHERITS → dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- dict2model.fields.StrEnum — DECLARES_METHOD → dict2model.fields.StrEnum._convert (Runtime class dictionary)
- dict2model.fields.StrEnum — INHERITS → dict2model.fields.StrictEnum (Runtime class __bases__)
- dict2model.fields.StrictEnum — DECLARES_METHOD → dict2model.fields.StrictEnum._convert (Runtime class dictionary)
- dict2model.fields.StrictEnum — DECLARES_METHOD → dict2model.fields.StrictEnum._deserialize (Runtime class dictionary)
- dict2model.fields.StrictEnum — DECLARES_METHOD → dict2model.fields.StrictEnum._serialize (Runtime class dictionary)
- dict2model.fields.StrictEnum — INHERITS → dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.String — DECLARES_METHOD → dict2model.fields.String._convert (Runtime class dictionary)
- dict2model.fields.String — DECLARES_METHOD → dict2model.fields.String._deserialize (Runtime class dictionary)
- dict2model.fields.String — DECLARES_METHOD → dict2model.fields.String._serialize (Runtime class dictionary)
- dict2model.fields.String — INHERITS → dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.UniCapList — DECLARES_METHOD → dict2model.fields.UniCapList._convert (Runtime class dictionary)
- dict2model.fields.UniCapList — INHERITS → dict2model.fields.List (Runtime class __bases__)
- dict2model.fields.Url — INHERITS → dict2model.fields.String (Runtime class __bases__)
- dict2model.fields.ValidationErrorMessage — DECLARES_PROPERTY → dict2model.fields.ValidationErrorMessage.data (Runtime property descriptor)
- dict2model.fields.ValidationErrorMessage — INHERITS → __builtin__.object (Runtime class __bases__)
- dict2model.fields.ValidationError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- dict2model.fields.Vector2 — DECLARES_METHOD → dict2model.fields.Vector2._serialize (Runtime class dictionary)
- dict2model.fields.Vector2 — DECLARES_METHOD → dict2model.fields.Vector2.deserialize (Runtime class dictionary)
- dict2model.fields.Vector2 — INHERITS → dict2model.fields.ListFromString (Runtime class __bases__)
- dict2model.fields.Vector3 — INHERITS → dict2model.fields.Vector2 (Runtime class __bases__)
- dict2model.fields.Vector4 — INHERITS → dict2model.fields.Vector2 (Runtime class __bases__)
- dict2model.fields.datetime — INHERITS → datetime.date (Runtime class __bases__)
- dict2model.fields — IMPORTS → Math (Runtime module namespace reference)
- dict2model.fields — IMPORTS → dict2model.utils (Runtime module namespace reference)
- dict2model.fields — IMPORTS → dict2model.validate (Runtime module namespace reference)
- dict2model.fields — IMPORTS → enum (Runtime module namespace reference)
- dict2model.fields — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:04Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 69 relationships.
