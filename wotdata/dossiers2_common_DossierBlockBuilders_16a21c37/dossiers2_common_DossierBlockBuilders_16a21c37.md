# dossiers2.common.DossierBlockBuilders runtime API

- Module: dossiers2.common.DossierBlockBuilders
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:01Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### dossiers2.common.DossierBlockBuilders

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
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
    "TYPE_BLOCK_BUILDER", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Type", 
    "Union", 
    "_SUPPORTED_FORMATS", 
    "absolute_import", 
    "array", 
    "range", 
    "struct", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "xrange", 
    "zip"
  ]
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BinarySetDossierBlockBuilder__buildValueToPosition", 
    "build"
  ], 
  "bases": [
    "dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout"
  ]
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition

- Kind: method
- Signature: (self, valueNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack

- Kind: method
- Signature: (self, packedStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.add

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### dossiers2.common.DossierBlockBuilders.ComponentBinSerializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### dossiers2.common.DossierBlockBuilders.ComponentBinSerializer._ComponentBinSerializer__serialize

- Kind: method
- Signature: (self, value, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ComponentBinSerializer"
}

### dossiers2.common.DossierBlockBuilders.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Kind: method
- Signature: (self, value, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ComponentBinSerializer"
}

### dossiers2.common.DossierBlockBuilders.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ComponentBinSerializer"
}

### dossiers2.common.DossierBlockBuilders.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ComponentBinSerializer"
}

### dossiers2.common.DossierBlockBuilders.ComponentBinSerializer.serialize

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ComponentBinSerializer"
}

### dossiers2.common.DossierBlockBuilders.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### dossiers2.common.DossierBlockBuilders.DictBlockBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.common.DossierBlockBuilders.DictBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictBlockBuilder"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr._DictDossierBlockDescr__unpack

- Kind: method
- Signature: (self, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.setdefault

- Kind: method
- Signature: (self, key, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface"
}

### dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface"
}

### dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface"
}

### dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface"
}

### dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "build", 
    "name", 
    "recordsLayout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout"
}

### dossiers2.common.DossierBlockBuilders.Iterable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### dossiers2.common.DossierBlockBuilders.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.DossierBlockBuilders.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### dossiers2.common.DossierBlockBuilders.ListBlockBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.common.DossierBlockBuilders.ListBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListBlockBuilder"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr._ListDossierBlockDescr__unpack

- Kind: method
- Signature: (self, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.append

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.extend

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.SerializableBlockBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout"
  ]
}

### dossiers2.common.DossierBlockBuilders.SerializableBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableBlockBuilder"
}

### dossiers2.common.DossierBlockBuilders.SerializableBlockDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.SerializableComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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

### dossiers2.common.DossierBlockBuilders.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableComponent"
}

### dossiers2.common.DossierBlockBuilders.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableComponent"
}

### dossiers2.common.DossierBlockBuilders.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableComponent"
}

### dossiers2.common.DossierBlockBuilders.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableComponent"
}

### dossiers2.common.DossierBlockBuilders.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableComponent"
}

### dossiers2.common.DossierBlockBuilders.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableComponent"
}

### dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.StaticSizeBlockBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout"
  ]
}

### dossiers2.common.DossierBlockBuilders.StaticSizeBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.StaticSizeBlockBuilder"
}

### dossiers2.common.DossierBlockBuilders.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### dossiers2.common.DossierBlockBuilders.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### dossiers2.common.DossierBlockBuilders.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### dossiers2.common.DossierBlockBuilders.array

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
  "attribute_count": 50, 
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

### dossiers2.common.DossierBlockBuilders.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### dossiers2.common.DossierBlockBuilders.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.range"
}

### dossiers2.common.DossierBlockBuilders.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.range"
}

### dossiers2.common.DossierBlockBuilders.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBlockBuilders.range"
}

### dossiers2.common.DossierBlockBuilders.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.common.DossierBlockBuilders.range"
}

### dossiers2.common.DossierBlockBuilders.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.common.DossierBlockBuilders.range"
}

### dossiers2.common.DossierBlockBuilders.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.common.DossierBlockBuilders.range"
}

### dossiers2.common.DossierBlockBuilders.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.DossierBlockBuilders.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.DossierBlockBuilders.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.common.DossierBlockBuilders.zip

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
  "attribute_count": 5, 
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

- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder.build (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder — INHERITS → dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.add (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.ComponentBinSerializer — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ComponentBinSerializer — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ComponentBinSerializer — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ComponentBinSerializer — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ComponentBinSerializer — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.ComponentBinSerializer.serialize (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ComponentBinSerializer — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.DictBlockBuilder — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DictBlockBuilder.build (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictBlockBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr._DictDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.items (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.iteritems (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.iterkeys (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.itervalues (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.keys (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.pop (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.setdefault (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.values (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface.clear (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface.expand (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout.build (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.Iterable — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.Iterable — INHERITS → typing.Generic (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.ListBlockBuilder — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.ListBlockBuilder.build (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListBlockBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr._ListDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.append (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.count (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.extend (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.List — INHERITS → __builtin__.list (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.SerializableBlockBuilder — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.SerializableBlockBuilder.build (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableBlockBuilder — INHERITS → dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.SerializableBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.clear (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.get (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.SerializableComponent — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableComponent — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableComponent — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.SerializableComponent.copy (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableComponent — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.SerializableComponent.isFilled (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableComponent — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.SerializableComponent.to_dict (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableComponent — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.SerializableComponent.weak_eq (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.StaticSizeBlockBuilder — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.StaticSizeBlockBuilder.build (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.StaticSizeBlockBuilder — INHERITS → dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.Type — INHERITS → typing.Generic (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.array — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.range — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.range._newrange__getitem_slice (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.range — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.range.count (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.range — DECLARES_METHOD → dossiers2.common.DossierBlockBuilders.range.index (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.range — DECLARES_PROPERTY → dossiers2.common.DossierBlockBuilders.range.start (Runtime property descriptor)
- dossiers2.common.DossierBlockBuilders.range — DECLARES_PROPERTY → dossiers2.common.DossierBlockBuilders.range.step (Runtime property descriptor)
- dossiers2.common.DossierBlockBuilders.range — DECLARES_PROPERTY → dossiers2.common.DossierBlockBuilders.range.stop (Runtime property descriptor)
- dossiers2.common.DossierBlockBuilders.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders — IMPORTS → struct (Runtime module namespace reference)
- dossiers2.common.DossierBlockBuilders — IMPORTS → typing (Runtime module namespace reference)
- dossiers2.common.DossierBlockBuilders — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:14Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 103 relationships.
