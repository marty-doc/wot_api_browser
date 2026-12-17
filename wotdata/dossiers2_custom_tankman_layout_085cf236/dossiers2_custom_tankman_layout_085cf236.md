# dossiers2.custom.tankman_layout runtime API

- Module: dossiers2.custom.tankman_layout
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:20Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### dossiers2.custom.tankman_layout

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "Any", 
    "BIT_STORAGES", 
    "BinarySetDossierBlockBuilder", 
    "BinarySetDossierBlockDescr", 
    "Callable", 
    "ComponentBinSerializer", 
    "Dict", 
    "DictBlockBuilder", 
    "DictDossierBlockDescr", 
    "DossierBlockDescrInterface", 
    "IBlockBuilderWithRecordsLayout", 
    "Iterable", 
    "LOG_ERROR", 
    "List", 
    "ListBlockBuilder", 
    "ListDossierBlockDescr", 
    "RECORDS", 
    "RECORD_INDICES", 
    "SerializableBlockBuilder", 
    "SerializableBlockDescr", 
    "SerializableComponent", 
    "SerializableComponentChildType", 
    "StaticDossierBlockDescr", 
    "StaticSizeBlockBuilder", 
    "TMAN_ACHIEVEMENTS_BLOCK_LAYOUT", 
    "TYPE_BLOCK_BUILDER", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Type", 
    "Union", 
    "_tankmanAchievementsBlockBuilder", 
    "_tmanTotalBlockBuilder", 
    "_tmanTotalBlockLayout", 
    "absolute_import", 
    "array", 
    "range", 
    "struct", 
    "tmanDossierLayout", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "xrange", 
    "zip"
  ]
}

### dossiers2.custom.tankman_layout.BinarySetDossierBlockBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BinarySetDossierBlockBuilder__buildValueToPosition", 
    "build"
  ], 
  "bases": [
    "dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout"
  ]
}

### dossiers2.custom.tankman_layout.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition

- Kind: method
- Signature: (self, valueNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.BinarySetDossierBlockBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valueNames"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlockBuilders.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.BinarySetDossierBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.BinarySetDossierBlockBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dossierDescr", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBlockBuilders.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BinarySetDossierBlockDescr__cleanEmptyBytes", 
    "_BinarySetDossierBlockDescr__findSizeDiff", 
    "_BinarySetDossierBlockDescr__toSet", 
    "_BinarySetDossierBlockDescr__unpack", 
    "add", 
    "clear", 
    "eventsEnabled", 
    "expand", 
    "getChanges", 
    "remove", 
    "updateDossierCompDescr"
  ], 
  "bases": [
    "dossiers2.common.DossierBlocks.DossierBlockDescrInterface"
  ]
}

### dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 978, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack

- Kind: method
- Signature: (self, packedStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr.add

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 939, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossierCompDescrArray", 
      "offset", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### dossiers2.custom.tankman_layout.ComponentBinSerializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ComponentBinSerializer__serialize", 
    "_ComponentBinSerializer__serializeArray", 
    "_ComponentBinSerializer__serializeCustomType", 
    "_ComponentBinSerializer__serializeString", 
    "serialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.custom.tankman_layout.ComponentBinSerializer._ComponentBinSerializer__serialize

- Kind: method
- Signature: (self, value, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.ComponentBinSerializer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "itemType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_serializer.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Kind: method
- Signature: (self, value, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.ComponentBinSerializer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "itemType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_serializer.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.ComponentBinSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_serializer.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.ComponentBinSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_serializer.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.ComponentBinSerializer.serialize

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.ComponentBinSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "target"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_serializer.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.Dict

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

### dossiers2.custom.tankman_layout.DictBlockBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.custom.tankman_layout.DictBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DictBlockBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dossierDescr", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBlockBuilders.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DictDossierBlockDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_DictDossierBlockDescr__unpack", 
    "clear", 
    "eventsEnabled", 
    "expand", 
    "get", 
    "getChanges", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "pop", 
    "setdefault", 
    "updateDossierCompDescr", 
    "values"
  ], 
  "bases": [
    "dossiers2.common.DossierBlocks.DossierBlockDescrInterface"
  ]
}

### dossiers2.custom.tankman_layout.DictDossierBlockDescr._DictDossierBlockDescr__unpack

- Kind: method
- Signature: (self, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DictDossierBlockDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DictDossierBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DictDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DictDossierBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DictDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DictDossierBlockDescr.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DictDossierBlockDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DictDossierBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DictDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DictDossierBlockDescr.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DictDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DictDossierBlockDescr.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DictDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DictDossierBlockDescr.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DictDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DictDossierBlockDescr.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DictDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DictDossierBlockDescr.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DictDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DictDossierBlockDescr.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DictDossierBlockDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DictDossierBlockDescr.setdefault

- Kind: method
- Signature: (self, key, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DictDossierBlockDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DictDossierBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DictDossierBlockDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossierCompDescrArray", 
      "offset", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DictDossierBlockDescr.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DictDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DossierBlockDescrInterface

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "eventsEnabled", 
    "expand", 
    "getChanges", 
    "updateDossierCompDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.custom.tankman_layout.DossierBlockDescrInterface.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DossierBlockDescrInterface", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DossierBlockDescrInterface.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DossierBlockDescrInterface", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DossierBlockDescrInterface.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DossierBlockDescrInterface", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.DossierBlockDescrInterface.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.DossierBlockDescrInterface", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossierCompDescrArray", 
      "offset", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.IBlockBuilderWithRecordsLayout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "build", 
    "name", 
    "recordsLayout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.custom.tankman_layout.IBlockBuilderWithRecordsLayout.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.IBlockBuilderWithRecordsLayout", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dossierDescr", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBlockBuilders.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.Iterable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Iterable", 
    "typing.Generic"
  ]
}

### dossiers2.custom.tankman_layout.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### dossiers2.custom.tankman_layout.List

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
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### dossiers2.custom.tankman_layout.ListBlockBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.custom.tankman_layout.ListBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.ListBlockBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dossierDescr", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBlockBuilders.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.ListDossierBlockDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ListDossierBlockDescr__unpack", 
    "append", 
    "clear", 
    "count", 
    "eventsEnabled", 
    "expand", 
    "extend", 
    "getChanges", 
    "remove", 
    "updateDossierCompDescr"
  ], 
  "bases": [
    "dossiers2.common.DossierBlocks.DossierBlockDescrInterface"
  ]
}

### dossiers2.custom.tankman_layout.ListDossierBlockDescr._ListDossierBlockDescr__unpack

- Kind: method
- Signature: (self, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.ListDossierBlockDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.ListDossierBlockDescr.append

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.ListDossierBlockDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.ListDossierBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.ListDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.ListDossierBlockDescr.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.ListDossierBlockDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.ListDossierBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.ListDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.ListDossierBlockDescr.extend

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.ListDossierBlockDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.ListDossierBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.ListDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.ListDossierBlockDescr.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.ListDossierBlockDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.ListDossierBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.ListDossierBlockDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossierCompDescrArray", 
      "offset", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.SerializableBlockBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout"
  ]
}

### dossiers2.custom.tankman_layout.SerializableBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.SerializableBlockBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dossierDescr", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBlockBuilders.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.SerializableBlockDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "expand", 
    "get", 
    "getChanges", 
    "updateDossierCompDescr"
  ], 
  "bases": [
    "dossiers2.common.DossierBlocks.DossierBlockDescrInterface"
  ]
}

### dossiers2.custom.tankman_layout.SerializableBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.SerializableBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.SerializableBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.SerializableBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 1151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.SerializableBlockDescr.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.SerializableBlockDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.SerializableBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.SerializableBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 1171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.SerializableBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.SerializableBlockDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossierCompDescrArray", 
      "offset", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 1178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.SerializableComponent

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

### dossiers2.custom.tankman_layout.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.SerializableComponent", 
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

### dossiers2.custom.tankman_layout.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.SerializableComponent", 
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

### dossiers2.custom.tankman_layout.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.SerializableComponent", 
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

### dossiers2.custom.tankman_layout.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.SerializableComponent", 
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

### dossiers2.custom.tankman_layout.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.SerializableComponent", 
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

### dossiers2.custom.tankman_layout.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.SerializableComponent", 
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

### dossiers2.custom.tankman_layout.StaticDossierBlockDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_StaticDossierBlockDescr__getValuesForPacking", 
    "clear", 
    "eventsEnabled", 
    "expand", 
    "get", 
    "getChanges", 
    "updateDossierCompDescr"
  ], 
  "bases": [
    "dossiers2.common.DossierBlocks.DossierBlockDescrInterface"
  ]
}

### dossiers2.custom.tankman_layout.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.StaticDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.StaticDossierBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.StaticDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.StaticDossierBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.StaticDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.StaticDossierBlockDescr.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.StaticDossierBlockDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.StaticDossierBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.StaticDossierBlockDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.StaticDossierBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.StaticDossierBlockDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossierCompDescrArray", 
      "offset", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierBlocks.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.StaticSizeBlockBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout"
  ]
}

### dossiers2.custom.tankman_layout.StaticSizeBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.StaticSizeBlockBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dossierDescr", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBlockBuilders.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### dossiers2.custom.tankman_layout.Tuple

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
    "__builtin__.tuple"
  ]
}

### dossiers2.custom.tankman_layout.Type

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
    "typing.Generic"
  ]
}

### dossiers2.custom.tankman_layout._tankmanAchievementsBlockBuilder

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "_StaticSizeBlockBuilder__layout", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_StaticSizeBlockBuilder__format", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_StaticSizeBlockBuilder__logRecords", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_StaticSizeBlockBuilder__initialData", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "recordsLayout", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_StaticSizeBlockBuilder__packing", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_StaticSizeBlockBuilder__popUpRecords", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_StaticSizeBlockBuilder__blockSize", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_StaticSizeBlockBuilder__eventsHandlers", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dossiers2.common.DossierBlockBuilders.StaticSizeBlockBuilder"
}

### dossiers2.custom.tankman_layout._tmanTotalBlockBuilder

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "_StaticSizeBlockBuilder__layout", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_StaticSizeBlockBuilder__format", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_StaticSizeBlockBuilder__logRecords", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_StaticSizeBlockBuilder__initialData", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "recordsLayout", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_StaticSizeBlockBuilder__packing", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_StaticSizeBlockBuilder__popUpRecords", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_StaticSizeBlockBuilder__blockSize", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_StaticSizeBlockBuilder__eventsHandlers", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dossiers2.common.DossierBlockBuilders.StaticSizeBlockBuilder"
}

### dossiers2.custom.tankman_layout.array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

array(typecode [, initializer]) -> array

Return a new array whose items are restricted by typecode, and
initialized from the optional initializer value, which must be a list,
string or iterable over elements of the appropriate type.

Arrays represent basic values and behave very much like lists, except
the type of objects stored in them is constrained.

Methods:

append() -- append a new item to the end of the array
buffer_info() -- return information giving the current memory info
byteswap() -- byteswap all the items of the array
count() -- return number of occurrences of an object
extend() -- extend array by appending multiple elements from an iterable
fromfile() -- read items from a file object
fromlist() -- append items from the list
fromstring() -- append items from the string
index() -- return index of first occurrence of an object
insert() -- insert a new item into the array at a provided position
pop() -- remove and return item (default last)
read() -- DEPRECATED, use fromfile()
remove() -- remove first occurrence of an object
reverse() -- reverse the order of the items in the array
tofile() -- write all items to a file object
tolist() -- return the array converted to an ordinary list
tostring() -- return the array converted to a string
write() -- DEPRECATED, use tofile()

Attributes:

typecode -- the typecode character used to create the array
itemsize -- the length in bytes of one array item


Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "append", 
    "buffer_info", 
    "byteswap", 
    "count", 
    "extend", 
    "fromfile", 
    "fromlist", 
    "fromstring", 
    "fromunicode", 
    "index", 
    "insert", 
    "itemsize", 
    "pop", 
    "read", 
    "remove", 
    "reverse", 
    "tofile", 
    "tolist", 
    "tostring", 
    "tounicode", 
    "typecode", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.custom.tankman_layout.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### dossiers2.custom.tankman_layout.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.tankman_layout.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.tankman_layout.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.tankman_layout.range"
}

### dossiers2.custom.tankman_layout.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.tankman_layout.range"
}

### dossiers2.custom.tankman_layout.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.tankman_layout.range"
}

### dossiers2.custom.tankman_layout.viewitems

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

### dossiers2.custom.tankman_layout.viewvalues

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

### dossiers2.custom.tankman_layout.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.custom.tankman_layout.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- dossiers2.custom.tankman_layout.BinarySetDossierBlockBuilder — DECLARES_METHOD → dossiers2.custom.tankman_layout.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition (Runtime class dictionary)
- dossiers2.custom.tankman_layout.BinarySetDossierBlockBuilder — DECLARES_METHOD → dossiers2.custom.tankman_layout.BinarySetDossierBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.tankman_layout.BinarySetDossierBlockBuilder — INHERITS → dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes (Runtime class dictionary)
- dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff (Runtime class dictionary)
- dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet (Runtime class dictionary)
- dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr.add (Runtime class dictionary)
- dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.tankman_layout.BinarySetDossierBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.tankman_layout.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.tankman_layout.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- dossiers2.custom.tankman_layout.ComponentBinSerializer — DECLARES_METHOD → dossiers2.custom.tankman_layout.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- dossiers2.custom.tankman_layout.ComponentBinSerializer — DECLARES_METHOD → dossiers2.custom.tankman_layout.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- dossiers2.custom.tankman_layout.ComponentBinSerializer — DECLARES_METHOD → dossiers2.custom.tankman_layout.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- dossiers2.custom.tankman_layout.ComponentBinSerializer — DECLARES_METHOD → dossiers2.custom.tankman_layout.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- dossiers2.custom.tankman_layout.ComponentBinSerializer — DECLARES_METHOD → dossiers2.custom.tankman_layout.ComponentBinSerializer.serialize (Runtime class dictionary)
- dossiers2.custom.tankman_layout.ComponentBinSerializer — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.tankman_layout.DictBlockBuilder — DECLARES_METHOD → dossiers2.custom.tankman_layout.DictBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DictBlockBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.tankman_layout.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.DictDossierBlockDescr._DictDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.DictDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.DictDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.DictDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.DictDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.DictDossierBlockDescr.items (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.DictDossierBlockDescr.iteritems (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.DictDossierBlockDescr.iterkeys (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.DictDossierBlockDescr.itervalues (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.DictDossierBlockDescr.keys (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.DictDossierBlockDescr.pop (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.DictDossierBlockDescr.setdefault (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.DictDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.DictDossierBlockDescr.values (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DictDossierBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.tankman_layout.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- dossiers2.custom.tankman_layout.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- dossiers2.custom.tankman_layout.DossierBlockDescrInterface — DECLARES_METHOD → dossiers2.custom.tankman_layout.DossierBlockDescrInterface.clear (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DossierBlockDescrInterface — DECLARES_METHOD → dossiers2.custom.tankman_layout.DossierBlockDescrInterface.expand (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DossierBlockDescrInterface — DECLARES_METHOD → dossiers2.custom.tankman_layout.DossierBlockDescrInterface.getChanges (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DossierBlockDescrInterface — DECLARES_METHOD → dossiers2.custom.tankman_layout.DossierBlockDescrInterface.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.tankman_layout.DossierBlockDescrInterface — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.tankman_layout.IBlockBuilderWithRecordsLayout — DECLARES_METHOD → dossiers2.custom.tankman_layout.IBlockBuilderWithRecordsLayout.build (Runtime class dictionary)
- dossiers2.custom.tankman_layout.IBlockBuilderWithRecordsLayout — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.tankman_layout.Iterable — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- dossiers2.custom.tankman_layout.Iterable — INHERITS → typing.Generic (Runtime class __bases__)
- dossiers2.custom.tankman_layout.ListBlockBuilder — DECLARES_METHOD → dossiers2.custom.tankman_layout.ListBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.tankman_layout.ListBlockBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.tankman_layout.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.ListDossierBlockDescr._ListDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.tankman_layout.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.ListDossierBlockDescr.append (Runtime class dictionary)
- dossiers2.custom.tankman_layout.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.ListDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.tankman_layout.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.ListDossierBlockDescr.count (Runtime class dictionary)
- dossiers2.custom.tankman_layout.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.ListDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.tankman_layout.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.ListDossierBlockDescr.extend (Runtime class dictionary)
- dossiers2.custom.tankman_layout.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.ListDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.tankman_layout.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.ListDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.custom.tankman_layout.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.ListDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.tankman_layout.ListDossierBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.tankman_layout.List — INHERITS → __builtin__.list (Runtime class __bases__)
- dossiers2.custom.tankman_layout.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- dossiers2.custom.tankman_layout.SerializableBlockBuilder — DECLARES_METHOD → dossiers2.custom.tankman_layout.SerializableBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.tankman_layout.SerializableBlockBuilder — INHERITS → dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.tankman_layout.SerializableBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.SerializableBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.tankman_layout.SerializableBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.SerializableBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.tankman_layout.SerializableBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.SerializableBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.tankman_layout.SerializableBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.SerializableBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.tankman_layout.SerializableBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.SerializableBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.tankman_layout.SerializableBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.tankman_layout.SerializableComponent — DECLARES_METHOD → dossiers2.custom.tankman_layout.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- dossiers2.custom.tankman_layout.SerializableComponent — DECLARES_METHOD → dossiers2.custom.tankman_layout.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- dossiers2.custom.tankman_layout.SerializableComponent — DECLARES_METHOD → dossiers2.custom.tankman_layout.SerializableComponent.copy (Runtime class dictionary)
- dossiers2.custom.tankman_layout.SerializableComponent — DECLARES_METHOD → dossiers2.custom.tankman_layout.SerializableComponent.isFilled (Runtime class dictionary)
- dossiers2.custom.tankman_layout.SerializableComponent — DECLARES_METHOD → dossiers2.custom.tankman_layout.SerializableComponent.to_dict (Runtime class dictionary)
- dossiers2.custom.tankman_layout.SerializableComponent — DECLARES_METHOD → dossiers2.custom.tankman_layout.SerializableComponent.weak_eq (Runtime class dictionary)
- dossiers2.custom.tankman_layout.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.tankman_layout.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking (Runtime class dictionary)
- dossiers2.custom.tankman_layout.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.StaticDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.tankman_layout.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.StaticDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.tankman_layout.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.StaticDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.tankman_layout.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.StaticDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.tankman_layout.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.tankman_layout.StaticDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.tankman_layout.StaticDossierBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.tankman_layout.StaticSizeBlockBuilder — DECLARES_METHOD → dossiers2.custom.tankman_layout.StaticSizeBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.tankman_layout.StaticSizeBlockBuilder — INHERITS → dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.tankman_layout.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- dossiers2.custom.tankman_layout.Type — INHERITS → typing.Generic (Runtime class __bases__)
- dossiers2.custom.tankman_layout.array — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.tankman_layout.range — DECLARES_METHOD → dossiers2.custom.tankman_layout.range._newrange__getitem_slice (Runtime class dictionary)
- dossiers2.custom.tankman_layout.range — DECLARES_METHOD → dossiers2.custom.tankman_layout.range.count (Runtime class dictionary)
- dossiers2.custom.tankman_layout.range — DECLARES_METHOD → dossiers2.custom.tankman_layout.range.index (Runtime class dictionary)
- dossiers2.custom.tankman_layout.range — DECLARES_PROPERTY → dossiers2.custom.tankman_layout.range.start (Runtime property descriptor)
- dossiers2.custom.tankman_layout.range — DECLARES_PROPERTY → dossiers2.custom.tankman_layout.range.step (Runtime property descriptor)
- dossiers2.custom.tankman_layout.range — DECLARES_PROPERTY → dossiers2.custom.tankman_layout.range.stop (Runtime property descriptor)
- dossiers2.custom.tankman_layout.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- dossiers2.custom.tankman_layout.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.tankman_layout.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.tankman_layout — EXPOSES_RUNTIME_INSTANCE → dossiers2.common.DossierBlockBuilders.StaticSizeBlockBuilder (Instance found in module global namespace)
- dossiers2.custom.tankman_layout — IMPORTS → struct (Runtime module namespace reference)
- dossiers2.custom.tankman_layout — IMPORTS → typing (Runtime module namespace reference)
- dossiers2.custom.tankman_layout — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:20Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 105 relationships.
