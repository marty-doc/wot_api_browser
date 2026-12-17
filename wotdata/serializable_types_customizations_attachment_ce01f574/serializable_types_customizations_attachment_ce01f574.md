# serializable_types.customizations.attachment runtime API

- Module: serializable_types.customizations.attachment
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:08Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### serializable_types.customizations.attachment

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AttachmentComponent", 
    "C11nSerializationTypes", 
    "OrderedDict", 
    "ReflectionMetaclass", 
    "SerializableComponent", 
    "absolute_import", 
    "intField", 
    "with_metaclass"
  ]
}

### serializable_types.customizations.attachment.AttachmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "customType", 
    "fields", 
    "id", 
    "isRotated", 
    "rotated", 
    "scaleFactorId", 
    "setScaleFactorId", 
    "slotId"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### serializable_types.customizations.attachment.AttachmentComponent.isRotated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serializable_types.customizations.attachment.AttachmentComponent"
}

### serializable_types.customizations.attachment.AttachmentComponent.setScaleFactorId

- Kind: method
- Signature: (self, itemScaleFactorId, slotScaleFactorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.AttachmentComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemScaleFactorId", 
      "slotScaleFactorId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/attachment.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.C11nSerializationTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "DECAL", 
    "DEFAULT", 
    "INSIGNIA", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "SEQUENCE", 
    "STAT_TRACKER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serializable_types.customizations.attachment.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### serializable_types.customizations.attachment.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### serializable_types.customizations.attachment.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.ReflectionMetaclass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serializable_types.customizations.attachment.SerializableComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SerializableComponent__eq", 
    "_SerializableComponent__writeStr", 
    "copy", 
    "customType", 
    "fields", 
    "isFilled", 
    "preview", 
    "to_dict", 
    "weak_eq"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serializable_types.customizations.attachment.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.SerializableComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "ignoreFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.SerializableComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stream"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.SerializableComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.SerializableComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.SerializableComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.attachment.SerializableComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.intField

- Kind: function
- Signature: (default=0, nonXml=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "default", 
      "nonXml"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "False"
    ], 
    "filename": "scripts/common/serialization/field.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.attachment.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/patched_future.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- serializable_types.customizations.attachment.AttachmentComponent — DECLARES_METHOD → serializable_types.customizations.attachment.AttachmentComponent.setScaleFactorId (Runtime class dictionary)
- serializable_types.customizations.attachment.AttachmentComponent — DECLARES_PROPERTY → serializable_types.customizations.attachment.AttachmentComponent.isRotated (Runtime property descriptor)
- serializable_types.customizations.attachment.AttachmentComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.attachment.C11nSerializationTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.attachment.OrderedDict — DECLARES_METHOD → serializable_types.customizations.attachment.OrderedDict.clear (Runtime class dictionary)
- serializable_types.customizations.attachment.OrderedDict — DECLARES_METHOD → serializable_types.customizations.attachment.OrderedDict.copy (Runtime class dictionary)
- serializable_types.customizations.attachment.OrderedDict — DECLARES_METHOD → serializable_types.customizations.attachment.OrderedDict.fromkeys (Runtime class dictionary)
- serializable_types.customizations.attachment.OrderedDict — DECLARES_METHOD → serializable_types.customizations.attachment.OrderedDict.items (Runtime class dictionary)
- serializable_types.customizations.attachment.OrderedDict — DECLARES_METHOD → serializable_types.customizations.attachment.OrderedDict.iteritems (Runtime class dictionary)
- serializable_types.customizations.attachment.OrderedDict — DECLARES_METHOD → serializable_types.customizations.attachment.OrderedDict.iterkeys (Runtime class dictionary)
- serializable_types.customizations.attachment.OrderedDict — DECLARES_METHOD → serializable_types.customizations.attachment.OrderedDict.itervalues (Runtime class dictionary)
- serializable_types.customizations.attachment.OrderedDict — DECLARES_METHOD → serializable_types.customizations.attachment.OrderedDict.keys (Runtime class dictionary)
- serializable_types.customizations.attachment.OrderedDict — DECLARES_METHOD → serializable_types.customizations.attachment.OrderedDict.move_to_end (Runtime class dictionary)
- serializable_types.customizations.attachment.OrderedDict — DECLARES_METHOD → serializable_types.customizations.attachment.OrderedDict.pop (Runtime class dictionary)
- serializable_types.customizations.attachment.OrderedDict — DECLARES_METHOD → serializable_types.customizations.attachment.OrderedDict.popitem (Runtime class dictionary)
- serializable_types.customizations.attachment.OrderedDict — DECLARES_METHOD → serializable_types.customizations.attachment.OrderedDict.setdefault (Runtime class dictionary)
- serializable_types.customizations.attachment.OrderedDict — DECLARES_METHOD → serializable_types.customizations.attachment.OrderedDict.update (Runtime class dictionary)
- serializable_types.customizations.attachment.OrderedDict — DECLARES_METHOD → serializable_types.customizations.attachment.OrderedDict.values (Runtime class dictionary)
- serializable_types.customizations.attachment.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- serializable_types.customizations.attachment.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- serializable_types.customizations.attachment.ReflectionMetaclass — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.attachment.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.attachment.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serializable_types.customizations.attachment.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.attachment.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serializable_types.customizations.attachment.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.attachment.SerializableComponent.copy (Runtime class dictionary)
- serializable_types.customizations.attachment.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.attachment.SerializableComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.attachment.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.attachment.SerializableComponent.to_dict (Runtime class dictionary)
- serializable_types.customizations.attachment.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.attachment.SerializableComponent.weak_eq (Runtime class dictionary)
- serializable_types.customizations.attachment.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:08Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 28 relationships.
