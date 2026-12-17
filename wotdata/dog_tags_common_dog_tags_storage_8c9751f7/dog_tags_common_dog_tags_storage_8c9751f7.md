# dog_tags_common.dog_tags_storage runtime API

- Module: dog_tags_common.dog_tags_storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:09Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### dog_tags_common.dog_tags_storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "DEFAULT_GRADE", 
    "DogTagComponent", 
    "EMPTY_PROGRESS_RECORD", 
    "ExtraDataStorage", 
    "NO_PROGRESS", 
    "PlayerDogTag", 
    "PlayerDogTagStorage", 
    "ProgressRecord", 
    "ProgressStorage", 
    "SkillDataRecord", 
    "Storage", 
    "UnlockedComponentsStorage", 
    "absolute_import", 
    "componentConfigAdapter", 
    "namedtuple", 
    "typing", 
    "viewitems"
  ]
}

### dog_tags_common.dog_tags_storage.DEFAULT_GRADE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dog_tags_common.dog_tags_storage.DogTagComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "compId", 
    "componentDefinition", 
    "grade", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dog_tags_common.dog_tags_storage.DogTagComponent.compId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.dog_tags_storage.DogTagComponent"
}

### dog_tags_common.dog_tags_storage.DogTagComponent.componentDefinition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.dog_tags_storage.DogTagComponent"
}

### dog_tags_common.dog_tags_storage.DogTagComponent.grade

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.dog_tags_storage.DogTagComponent"
}

### dog_tags_common.dog_tags_storage.DogTagComponent.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.dog_tags_storage.DogTagComponent"
}

### dog_tags_common.dog_tags_storage.EMPTY_PROGRESS_RECORD

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "value", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "grade", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "dog_tags_common.dog_tags_storage.ProgressRecord"
}

### dog_tags_common.dog_tags_storage.ExtraDataStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "default", 
    "empty", 
    "getSkillData", 
    "key", 
    "skillDataKey"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

### dog_tags_common.dog_tags_storage.ExtraDataStorage.default

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.ExtraDataStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.ExtraDataStorage.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.ExtraDataStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.ExtraDataStorage.getSkillData

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.ExtraDataStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.NO_PROGRESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dog_tags_common.dog_tags_storage.PlayerDogTag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fromDict", 
    "getComponentByType", 
    "getComponentIter", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dog_tags_common.dog_tags_storage.PlayerDogTag.fromDict

- Kind: method
- Signature: (dtDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTag", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dtDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.PlayerDogTag.getComponentByType

- Kind: method
- Signature: (self, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTag", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.PlayerDogTag.getComponentIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTag", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.PlayerDogTag.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTag", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.PlayerDogTagStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "buildComponentForAccount", 
    "buildPlayerDogTag", 
    "default", 
    "empty", 
    "get", 
    "getData", 
    "key"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

### dog_tags_common.dog_tags_storage.PlayerDogTagStorage.buildComponentForAccount

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.PlayerDogTagStorage.buildPlayerDogTag

- Kind: method
- Signature: (self, compIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compIds"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.PlayerDogTagStorage.default

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.PlayerDogTagStorage.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.PlayerDogTagStorage.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.PlayerDogTagStorage.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.ProgressRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ProgressRecord(value, grade)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "grade", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### dog_tags_common.dog_tags_storage.ProgressRecord._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressRecord", 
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

### dog_tags_common.dog_tags_storage.ProgressRecord._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ProgressRecord object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressRecord", 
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

### dog_tags_common.dog_tags_storage.ProgressRecord._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ProgressRecord object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressRecord", 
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

### dog_tags_common.dog_tags_storage.ProgressRecord.grade

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressRecord"
}

### dog_tags_common.dog_tags_storage.ProgressRecord.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressRecord"
}

### dog_tags_common.dog_tags_storage.ProgressStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "default", 
    "empty", 
    "get", 
    "getAllItems", 
    "key"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

### dog_tags_common.dog_tags_storage.ProgressStorage.default

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.ProgressStorage.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.ProgressStorage.get

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.ProgressStorage.getAllItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.SkillDataRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SkillDataRecord(date, value)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "date", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### dog_tags_common.dog_tags_storage.SkillDataRecord._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.SkillDataRecord", 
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

### dog_tags_common.dog_tags_storage.SkillDataRecord._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SkillDataRecord object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.SkillDataRecord", 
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

### dog_tags_common.dog_tags_storage.SkillDataRecord._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SkillDataRecord object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.SkillDataRecord", 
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

### dog_tags_common.dog_tags_storage.SkillDataRecord.date

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.dog_tags_storage.SkillDataRecord"
}

### dog_tags_common.dog_tags_storage.SkillDataRecord.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.dog_tags_storage.SkillDataRecord"
}

### dog_tags_common.dog_tags_storage.Storage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "default", 
    "empty", 
    "key"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dog_tags_common.dog_tags_storage.Storage.default

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.Storage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.Storage.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.Storage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.UnlockedComponentsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "default", 
    "empty", 
    "getAll", 
    "isUnlocked", 
    "key"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

### dog_tags_common.dog_tags_storage.UnlockedComponentsStorage.default

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.UnlockedComponentsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.UnlockedComponentsStorage.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.UnlockedComponentsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.UnlockedComponentsStorage.getAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.UnlockedComponentsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.UnlockedComponentsStorage.isUnlocked

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.dog_tags_storage.UnlockedComponentsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.dog_tags_storage.componentConfigAdapter

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### dog_tags_common.dog_tags_storage.namedtuple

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

### dog_tags_common.dog_tags_storage.viewitems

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

- dog_tags_common.dog_tags_storage.DogTagComponent — DECLARES_PROPERTY → dog_tags_common.dog_tags_storage.DogTagComponent.compId (Runtime property descriptor)
- dog_tags_common.dog_tags_storage.DogTagComponent — DECLARES_PROPERTY → dog_tags_common.dog_tags_storage.DogTagComponent.componentDefinition (Runtime property descriptor)
- dog_tags_common.dog_tags_storage.DogTagComponent — DECLARES_PROPERTY → dog_tags_common.dog_tags_storage.DogTagComponent.grade (Runtime property descriptor)
- dog_tags_common.dog_tags_storage.DogTagComponent — DECLARES_PROPERTY → dog_tags_common.dog_tags_storage.DogTagComponent.value (Runtime property descriptor)
- dog_tags_common.dog_tags_storage.DogTagComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.ExtraDataStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.ExtraDataStorage.default (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ExtraDataStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.ExtraDataStorage.empty (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ExtraDataStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.ExtraDataStorage.getSkillData (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ExtraDataStorage — INHERITS → dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.PlayerDogTagStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.PlayerDogTagStorage.buildComponentForAccount (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTagStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.PlayerDogTagStorage.buildPlayerDogTag (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTagStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.PlayerDogTagStorage.default (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTagStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.PlayerDogTagStorage.empty (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTagStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.PlayerDogTagStorage.get (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTagStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.PlayerDogTagStorage.getData (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTagStorage — INHERITS → dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.PlayerDogTag — DECLARES_METHOD → dog_tags_common.dog_tags_storage.PlayerDogTag.fromDict (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTag — DECLARES_METHOD → dog_tags_common.dog_tags_storage.PlayerDogTag.getComponentByType (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTag — DECLARES_METHOD → dog_tags_common.dog_tags_storage.PlayerDogTag.getComponentIter (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTag — DECLARES_METHOD → dog_tags_common.dog_tags_storage.PlayerDogTag.toDict (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTag — INHERITS → __builtin__.object (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.ProgressRecord — DECLARES_METHOD → dog_tags_common.dog_tags_storage.ProgressRecord._asdict (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ProgressRecord — DECLARES_METHOD → dog_tags_common.dog_tags_storage.ProgressRecord._make (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ProgressRecord — DECLARES_METHOD → dog_tags_common.dog_tags_storage.ProgressRecord._replace (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ProgressRecord — DECLARES_PROPERTY → dog_tags_common.dog_tags_storage.ProgressRecord.grade (Runtime property descriptor)
- dog_tags_common.dog_tags_storage.ProgressRecord — DECLARES_PROPERTY → dog_tags_common.dog_tags_storage.ProgressRecord.value (Runtime property descriptor)
- dog_tags_common.dog_tags_storage.ProgressRecord — INHERITS → __builtin__.tuple (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.ProgressStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.ProgressStorage.default (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ProgressStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.ProgressStorage.empty (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ProgressStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.ProgressStorage.get (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ProgressStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.ProgressStorage.getAllItems (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ProgressStorage — INHERITS → dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.SkillDataRecord — DECLARES_METHOD → dog_tags_common.dog_tags_storage.SkillDataRecord._asdict (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.SkillDataRecord — DECLARES_METHOD → dog_tags_common.dog_tags_storage.SkillDataRecord._make (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.SkillDataRecord — DECLARES_METHOD → dog_tags_common.dog_tags_storage.SkillDataRecord._replace (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.SkillDataRecord — DECLARES_PROPERTY → dog_tags_common.dog_tags_storage.SkillDataRecord.date (Runtime property descriptor)
- dog_tags_common.dog_tags_storage.SkillDataRecord — DECLARES_PROPERTY → dog_tags_common.dog_tags_storage.SkillDataRecord.value (Runtime property descriptor)
- dog_tags_common.dog_tags_storage.SkillDataRecord — INHERITS → __builtin__.tuple (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.Storage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.Storage.default (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.Storage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.Storage.empty (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.Storage — INHERITS → __builtin__.object (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.UnlockedComponentsStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.UnlockedComponentsStorage.default (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.UnlockedComponentsStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.UnlockedComponentsStorage.empty (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.UnlockedComponentsStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.UnlockedComponentsStorage.getAll (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.UnlockedComponentsStorage — DECLARES_METHOD → dog_tags_common.dog_tags_storage.UnlockedComponentsStorage.isUnlocked (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.UnlockedComponentsStorage — INHERITS → dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- dog_tags_common.dog_tags_storage — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- dog_tags_common.dog_tags_storage — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.dog_tags_storage.ProgressRecord (Instance found in module global namespace)
- dog_tags_common.dog_tags_storage — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:09Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 49 relationships.
