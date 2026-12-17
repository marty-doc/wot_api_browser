# serializable_types.customizations.personal_number runtime API

- Module: serializable_types.customizations.personal_number
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:10Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### serializable_types.customizations.personal_number

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ApplyArea", 
    "C11nSerializationTypes", 
    "Dict", 
    "OrderedDict", 
    "PersonalNumberComponent", 
    "ReflectionMetaclass", 
    "SerializableComponent", 
    "absolute_import", 
    "applyAreaEnumField", 
    "intField", 
    "strField", 
    "with_metaclass"
  ]
}

### serializable_types.customizations.personal_number.ApplyArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "ALL", 
    "CAMOUFLAGE_REGIONS", 
    "CAMOUFLAGE_REGIONS_VALUE", 
    "CHASSIS", 
    "CHASSIS_1", 
    "CHASSIS_2", 
    "CHASSIS_3", 
    "CHASSIS_PAINT_REGIONS", 
    "CHASSIS_REGIONS", 
    "CHASSIS_REGIONS_VALUE", 
    "DECAL_REGIONS", 
    "DECAL_REGIONS_VALUE", 
    "EMBLEM_REGIONS", 
    "EMBLEM_REGIONS_VALUE", 
    "GUN", 
    "GUN_1", 
    "GUN_2", 
    "GUN_3", 
    "GUN_CAMOUFLAGE_REGIONS", 
    "GUN_DECAL_REGIONS", 
    "GUN_EMBLEM_REGIONS", 
    "GUN_INSCRIPTION_REGIONS", 
    "GUN_INSIGNIA_REGIONS", 
    "GUN_PAINT_REGIONS", 
    "GUN_PERSONAL_NUMBER_REGIONS", 
    "GUN_REGIONS", 
    "GUN_REGIONS_VALUE", 
    "HULL", 
    "HULL_1", 
    "HULL_2", 
    "HULL_3", 
    "HULL_CAMOUFLAGE_REGIONS", 
    "HULL_DECAL_REGIONS", 
    "HULL_EMBLEM_REGIONS", 
    "HULL_INSCRIPTION_REGIONS", 
    "HULL_INSIGNIA_REGIONS", 
    "HULL_PAINT_REGIONS", 
    "HULL_PERSONAL_NUMBER_REGIONS", 
    "HULL_REGIONS", 
    "HULL_REGIONS_VALUE", 
    "INSCRIPTION_REGIONS", 
    "INSCRIPTION_REGIONS_VALUE", 
    "INSIGNIA_REGIONS", 
    "INSIGNIA_REGIONS_VALUE", 
    "MODIFICATION_REGIONS", 
    "NONE", 
    "PAINT_REGIONS", 
    "PAINT_REGIONS_VALUE", 
    "PERSONAL_NUMBER_REGIONS", 
    "PERSONAL_NUMBER_REGIONS_VALUE", 
    "RANGE", 
    "RANGE_REGIONS_VALUE", 
    "TURRET", 
    "TURRET_1", 
    "TURRET_2", 
    "TURRET_3", 
    "TURRET_CAMOUFLAGE_REGIONS", 
    "TURRET_DECAL_REGIONS", 
    "TURRET_EMBLEM_REGIONS", 
    "TURRET_INSCRIPTION_REGIONS", 
    "TURRET_INSIGNIA_REGIONS", 
    "TURRET_PAINT_REGIONS", 
    "TURRET_PERSONAL_NUMBER_REGIONS", 
    "TURRET_REGIONS", 
    "TURRET_REGIONS_VALUE", 
    "USER_PAINT_ALLOWED_REGIONS", 
    "getAppliedCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serializable_types.customizations.personal_number.ApplyArea.getAppliedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.ApplyArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "appliedTo", 
      "appliedRange"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "65535"
    ], 
    "filename": "scripts/common/items/components/c11n_constants.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.personal_number.C11nSerializationTypes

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

### serializable_types.customizations.personal_number.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### serializable_types.customizations.personal_number.OrderedDict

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

### serializable_types.customizations.personal_number.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.OrderedDict", 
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

### serializable_types.customizations.personal_number.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.OrderedDict", 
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

### serializable_types.customizations.personal_number.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.OrderedDict", 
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

### serializable_types.customizations.personal_number.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.OrderedDict", 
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

### serializable_types.customizations.personal_number.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.OrderedDict", 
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

### serializable_types.customizations.personal_number.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.OrderedDict", 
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

### serializable_types.customizations.personal_number.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.OrderedDict", 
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

### serializable_types.customizations.personal_number.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.OrderedDict", 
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

### serializable_types.customizations.personal_number.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.OrderedDict", 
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

### serializable_types.customizations.personal_number.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.OrderedDict", 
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

### serializable_types.customizations.personal_number.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.OrderedDict", 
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

### serializable_types.customizations.personal_number.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.OrderedDict", 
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

### serializable_types.customizations.personal_number.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.OrderedDict", 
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

### serializable_types.customizations.personal_number.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.OrderedDict", 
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

### serializable_types.customizations.personal_number.PersonalNumberComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "appliedTo", 
    "customType", 
    "fields", 
    "id", 
    "isFilled", 
    "number", 
    "toDict"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### serializable_types.customizations.personal_number.PersonalNumberComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.PersonalNumberComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/personal_number.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.personal_number.PersonalNumberComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.PersonalNumberComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/personal_number.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.personal_number.ReflectionMetaclass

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

### serializable_types.customizations.personal_number.SerializableComponent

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

### serializable_types.customizations.personal_number.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.SerializableComponent", 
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

### serializable_types.customizations.personal_number.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.SerializableComponent", 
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

### serializable_types.customizations.personal_number.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.SerializableComponent", 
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

### serializable_types.customizations.personal_number.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.SerializableComponent", 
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

### serializable_types.customizations.personal_number.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.SerializableComponent", 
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

### serializable_types.customizations.personal_number.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.personal_number.SerializableComponent", 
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

### serializable_types.customizations.personal_number.applyAreaEnumField

- Kind: function
- Signature: (default=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/serialization/field.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.personal_number.intField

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

### serializable_types.customizations.personal_number.strField

- Kind: function
- Signature: (default=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/serialization/field.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.personal_number.with_metaclass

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

- serializable_types.customizations.personal_number.ApplyArea — DECLARES_METHOD → serializable_types.customizations.personal_number.ApplyArea.getAppliedCount (Runtime class dictionary)
- serializable_types.customizations.personal_number.ApplyArea — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.personal_number.C11nSerializationTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.personal_number.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- serializable_types.customizations.personal_number.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- serializable_types.customizations.personal_number.OrderedDict — DECLARES_METHOD → serializable_types.customizations.personal_number.OrderedDict.clear (Runtime class dictionary)
- serializable_types.customizations.personal_number.OrderedDict — DECLARES_METHOD → serializable_types.customizations.personal_number.OrderedDict.copy (Runtime class dictionary)
- serializable_types.customizations.personal_number.OrderedDict — DECLARES_METHOD → serializable_types.customizations.personal_number.OrderedDict.fromkeys (Runtime class dictionary)
- serializable_types.customizations.personal_number.OrderedDict — DECLARES_METHOD → serializable_types.customizations.personal_number.OrderedDict.items (Runtime class dictionary)
- serializable_types.customizations.personal_number.OrderedDict — DECLARES_METHOD → serializable_types.customizations.personal_number.OrderedDict.iteritems (Runtime class dictionary)
- serializable_types.customizations.personal_number.OrderedDict — DECLARES_METHOD → serializable_types.customizations.personal_number.OrderedDict.iterkeys (Runtime class dictionary)
- serializable_types.customizations.personal_number.OrderedDict — DECLARES_METHOD → serializable_types.customizations.personal_number.OrderedDict.itervalues (Runtime class dictionary)
- serializable_types.customizations.personal_number.OrderedDict — DECLARES_METHOD → serializable_types.customizations.personal_number.OrderedDict.keys (Runtime class dictionary)
- serializable_types.customizations.personal_number.OrderedDict — DECLARES_METHOD → serializable_types.customizations.personal_number.OrderedDict.move_to_end (Runtime class dictionary)
- serializable_types.customizations.personal_number.OrderedDict — DECLARES_METHOD → serializable_types.customizations.personal_number.OrderedDict.pop (Runtime class dictionary)
- serializable_types.customizations.personal_number.OrderedDict — DECLARES_METHOD → serializable_types.customizations.personal_number.OrderedDict.popitem (Runtime class dictionary)
- serializable_types.customizations.personal_number.OrderedDict — DECLARES_METHOD → serializable_types.customizations.personal_number.OrderedDict.setdefault (Runtime class dictionary)
- serializable_types.customizations.personal_number.OrderedDict — DECLARES_METHOD → serializable_types.customizations.personal_number.OrderedDict.update (Runtime class dictionary)
- serializable_types.customizations.personal_number.OrderedDict — DECLARES_METHOD → serializable_types.customizations.personal_number.OrderedDict.values (Runtime class dictionary)
- serializable_types.customizations.personal_number.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- serializable_types.customizations.personal_number.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- serializable_types.customizations.personal_number.PersonalNumberComponent — DECLARES_METHOD → serializable_types.customizations.personal_number.PersonalNumberComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.personal_number.PersonalNumberComponent — DECLARES_METHOD → serializable_types.customizations.personal_number.PersonalNumberComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.personal_number.PersonalNumberComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.personal_number.ReflectionMetaclass — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.personal_number.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.personal_number.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serializable_types.customizations.personal_number.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.personal_number.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serializable_types.customizations.personal_number.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.personal_number.SerializableComponent.copy (Runtime class dictionary)
- serializable_types.customizations.personal_number.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.personal_number.SerializableComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.personal_number.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.personal_number.SerializableComponent.to_dict (Runtime class dictionary)
- serializable_types.customizations.personal_number.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.personal_number.SerializableComponent.weak_eq (Runtime class dictionary)
- serializable_types.customizations.personal_number.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:10Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 32 relationships.
