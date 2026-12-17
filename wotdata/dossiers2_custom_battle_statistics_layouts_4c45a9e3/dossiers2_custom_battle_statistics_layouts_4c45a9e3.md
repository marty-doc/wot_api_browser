# dossiers2.custom.battle_statistics_layouts runtime API

- Module: dossiers2.custom.battle_statistics_layouts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:14Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### dossiers2.custom.battle_statistics_layouts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "A15X15_2_BLOCK_LAYOUT", 
    "A15X15_BLOCK_LAYOUT", 
    "A15X15_STATS_DEPENDENCIES", 
    "A30X30_BLOCK_LAYOUT", 
    "A7X7_BLOCK_LAYOUT", 
    "A7X7_STATS_DEPENDENCIES", 
    "Any", 
    "BIT_STORAGES", 
    "BinarySetDossierBlockBuilder", 
    "BinarySetDossierBlockDescr", 
    "CLAN2_BLOCK_LAYOUT", 
    "CLAN_BLOCK_LAYOUT", 
    "CLAN_STATS_DEPENDENCIES", 
    "COMP7_BLOCK_LAYOUT", 
    "COMPANY2_BLOCK_LAYOUT", 
    "COMPANY_BLOCK_LAYOUT", 
    "Callable", 
    "ComponentBinSerializer", 
    "Dict", 
    "DictBlockBuilder", 
    "DictDossierBlockDescr", 
    "DossierBlockDescrInterface", 
    "EPIC_BATTLE_BLOCK_LAYOUT", 
    "EPIC_BATTLE_VEHICLE_BLOCK_LAYOUT", 
    "FALLOUT_BLOCK_LAYOUT", 
    "FALLOUT_VEHICLE_BLOCK_LAYOUT", 
    "FALLOUT_VEHICLE_BLOCK_LAYOUT_BASE", 
    "FORT_BATTLES_STATS_DEPENDENCIES", 
    "FORT_BLOCK_LAYOUT", 
    "FORT_BLOCK_LAYOUT_BASE", 
    "FORT_SORTIES_STATS_DEPENDENCIES", 
    "GLOBAL_MAP_BLOCK_LAYOUT", 
    "HISTORICAL_BLOCK_LAYOUT", 
    "HISTORICAL_STATS_DEPENDENCIES", 
    "IBlockBuilderWithRecordsLayout", 
    "Iterable", 
    "LOG_ERROR", 
    "List", 
    "ListBlockBuilder", 
    "ListDossierBlockDescr", 
    "MAX_15x15_AND_BEST_VEHICLE_BLOCK_LAYOUT", 
    "MAX_15x15_BLOCK_LAYOUT", 
    "MAX_AND_BEST_VEHICLE_BLOCK_LAYOUT", 
    "MAX_BLOCK_LAYOUT", 
    "MAX_COMP7_BLOCK_LAYOUT", 
    "MAX_FALLOUT_BLOCK_LAYOUT", 
    "MAX_FALLOUT_BLOCK_LAYOUT_WITH_AVATAR", 
    "RANKED_BLOCK_LAYOUT", 
    "RATED_7X7_BLOCK_LAYOUT", 
    "RECORDS", 
    "RECORD_INDICES", 
    "SerializableBlockBuilder", 
    "SerializableBlockDescr", 
    "SerializableComponent", 
    "SerializableComponentChildType", 
    "StaticDossierBlockDescr", 
    "StaticSizeBlockBuilder", 
    "TOTAL_STATS_DEPENDENCIES", 
    "TYPE_BLOCK_BUILDER", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Type", 
    "Union", 
    "VEH_TYPE_FRAGS_DEPENDENCIES", 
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

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder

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

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition

- Kind: method
- Signature: (self, valueNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder", 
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

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder", 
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

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr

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

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack

- Kind: method
- Signature: (self, packedStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.add

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.Callable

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

### dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer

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

### dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer._ComponentBinSerializer__serialize

- Kind: method
- Signature: (self, value, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer", 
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

### dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Kind: method
- Signature: (self, value, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer", 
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

### dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer", 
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

### dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer", 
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

### dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer.serialize

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer", 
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

### dossiers2.custom.battle_statistics_layouts.Dict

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

### dossiers2.custom.battle_statistics_layouts.DictBlockBuilder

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

### dossiers2.custom.battle_statistics_layouts.DictBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictBlockBuilder", 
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

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr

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

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr._DictDossierBlockDescr__unpack

- Kind: method
- Signature: (self, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.setdefault

- Kind: method
- Signature: (self, key, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface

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

### dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface", 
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

### dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface", 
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

### dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface", 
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

### dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface", 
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

### dossiers2.custom.battle_statistics_layouts.IBlockBuilderWithRecordsLayout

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

### dossiers2.custom.battle_statistics_layouts.IBlockBuilderWithRecordsLayout.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.IBlockBuilderWithRecordsLayout", 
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

### dossiers2.custom.battle_statistics_layouts.Iterable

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

### dossiers2.custom.battle_statistics_layouts.LOG_ERROR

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

### dossiers2.custom.battle_statistics_layouts.List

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

### dossiers2.custom.battle_statistics_layouts.ListBlockBuilder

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

### dossiers2.custom.battle_statistics_layouts.ListBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListBlockBuilder", 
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

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr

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

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr._ListDossierBlockDescr__unpack

- Kind: method
- Signature: (self, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.append

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.extend

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.SerializableBlockBuilder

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

### dossiers2.custom.battle_statistics_layouts.SerializableBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableBlockBuilder", 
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

### dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr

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

### dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.SerializableComponent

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

### dossiers2.custom.battle_statistics_layouts.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableComponent", 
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

### dossiers2.custom.battle_statistics_layouts.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableComponent", 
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

### dossiers2.custom.battle_statistics_layouts.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableComponent", 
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

### dossiers2.custom.battle_statistics_layouts.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableComponent", 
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

### dossiers2.custom.battle_statistics_layouts.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableComponent", 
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

### dossiers2.custom.battle_statistics_layouts.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableComponent", 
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

### dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr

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

### dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr", 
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

### dossiers2.custom.battle_statistics_layouts.StaticSizeBlockBuilder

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

### dossiers2.custom.battle_statistics_layouts.StaticSizeBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.StaticSizeBlockBuilder", 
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

### dossiers2.custom.battle_statistics_layouts.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### dossiers2.custom.battle_statistics_layouts.Tuple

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

### dossiers2.custom.battle_statistics_layouts.Type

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

### dossiers2.custom.battle_statistics_layouts.array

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

### dossiers2.custom.battle_statistics_layouts.range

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

### dossiers2.custom.battle_statistics_layouts.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.range", 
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

### dossiers2.custom.battle_statistics_layouts.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.range", 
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

### dossiers2.custom.battle_statistics_layouts.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.range", 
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

### dossiers2.custom.battle_statistics_layouts.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.battle_statistics_layouts.range"
}

### dossiers2.custom.battle_statistics_layouts.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.battle_statistics_layouts.range"
}

### dossiers2.custom.battle_statistics_layouts.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.battle_statistics_layouts.range"
}

### dossiers2.custom.battle_statistics_layouts.viewitems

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

### dossiers2.custom.battle_statistics_layouts.viewvalues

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

### dossiers2.custom.battle_statistics_layouts.xrange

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

### dossiers2.custom.battle_statistics_layouts.zip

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

- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder — INHERITS → dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.add (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer.serialize (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.DictBlockBuilder — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DictBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictBlockBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr._DictDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.items (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.iteritems (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.iterkeys (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.itervalues (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.keys (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.pop (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.setdefault (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.values (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface.clear (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface.expand (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface.getChanges (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.IBlockBuilderWithRecordsLayout — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.IBlockBuilderWithRecordsLayout.build (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.IBlockBuilderWithRecordsLayout — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.Iterable — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.Iterable — INHERITS → typing.Generic (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.ListBlockBuilder — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.ListBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListBlockBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr._ListDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.append (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.count (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.extend (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.List — INHERITS → __builtin__.list (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.SerializableBlockBuilder — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.SerializableBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableBlockBuilder — INHERITS → dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.SerializableComponent — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableComponent — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableComponent — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.SerializableComponent.copy (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableComponent — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.SerializableComponent.isFilled (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableComponent — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.SerializableComponent.to_dict (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableComponent — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.SerializableComponent.weak_eq (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.StaticSizeBlockBuilder — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.StaticSizeBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.StaticSizeBlockBuilder — INHERITS → dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.Type — INHERITS → typing.Generic (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.array — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.range — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.range._newrange__getitem_slice (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.range — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.range.count (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.range — DECLARES_METHOD → dossiers2.custom.battle_statistics_layouts.range.index (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.range — DECLARES_PROPERTY → dossiers2.custom.battle_statistics_layouts.range.start (Runtime property descriptor)
- dossiers2.custom.battle_statistics_layouts.range — DECLARES_PROPERTY → dossiers2.custom.battle_statistics_layouts.range.step (Runtime property descriptor)
- dossiers2.custom.battle_statistics_layouts.range — DECLARES_PROPERTY → dossiers2.custom.battle_statistics_layouts.range.stop (Runtime property descriptor)
- dossiers2.custom.battle_statistics_layouts.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts — IMPORTS → struct (Runtime module namespace reference)
- dossiers2.custom.battle_statistics_layouts — IMPORTS → typing (Runtime module namespace reference)
- dossiers2.custom.battle_statistics_layouts — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:14Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 103 relationships.
