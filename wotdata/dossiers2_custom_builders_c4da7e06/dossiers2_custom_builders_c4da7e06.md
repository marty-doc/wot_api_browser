# dossiers2.custom.builders runtime API

- Module: dossiers2.custom.builders
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:14Z
- Symbols: 168
- Resources: 0

## Runtime symbols

### dossiers2.custom.builders

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 111, 
  "attribute_names": [
    "ACCOUNT_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "ACCOUNT_DOSSIER_VERSION", 
    "AccountDossierVersionUpdater", 
    "Any", 
    "BIT_STORAGES", 
    "BLOCK_SIZE_RECORD_FORMAT", 
    "BinarySetDossierBlockBuilder", 
    "BinarySetDossierBlockDescr", 
    "CLAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "CLAN_DOSSIER_VERSION", 
    "CLUB_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "CLUB_DOSSIER_VERSION", 
    "Callable", 
    "ClanDossierVersionUpdater", 
    "ClubDossierVersionUpdater", 
    "ComponentBinSerializer", 
    "DOSSIER_TYPE", 
    "Dict", 
    "DictBlockBuilder", 
    "DictDossierBlockDescr", 
    "DossierBlockDescrInterface", 
    "DossierBuilder", 
    "DossierVersionUpdaterBase", 
    "IBlockBuilderWithRecordsLayout", 
    "Iterable", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "List", 
    "ListBlockBuilder", 
    "ListDossierBlockDescr", 
    "RATED7X7_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "RATED7X7_DOSSIER_VERSION", 
    "RECORDS", 
    "RECORD_CONFIGS", 
    "RECORD_INDICES", 
    "Rated7x7DossierVersionUpdater", 
    "SerializableBlockBuilder", 
    "SerializableBlockDescr", 
    "SerializableComponent", 
    "SerializableComponentChildType", 
    "StaticDossierBlockDescr", 
    "StaticSizeBlockBuilder", 
    "TANKMAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "TANKMAN_DOSSIER_VERSION", 
    "TYPE_BLOCK_BUILDER", 
    "TYPE_CHECKING", 
    "TankmanDossierVersionUpdater", 
    "Tuple", 
    "Type", 
    "Union", 
    "VEHICLE_DOSSIER_MINIMAL_SUPPORTED_VERSION", 
    "VEHICLE_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "VEHICLE_DOSSIER_VERSION", 
    "VERSION_RECORD_FORMAT", 
    "VehicleDossierVersionUpdater", 
    "VersionUpdaterBase", 
    "_initializeNewDossier", 
    "absolute_import", 
    "accountDossierLayout", 
    "addBlock", 
    "addRecords", 
    "addSeasonRecord", 
    "archiveCutSeasons", 
    "archiveMaxSeasons", 
    "archiveSeasons", 
    "array", 
    "clanDossierLayout", 
    "clubDossierLayout", 
    "division", 
    "dossiers2", 
    "getAccountDossierDescr", 
    "getAccountDossierVersion", 
    "getBinarySetValue", 
    "getBlockCompDescr", 
    "getBlockSize", 
    "getClanDossierDescr", 
    "getClubDossierDescr", 
    "getDictBlockRecordValues", 
    "getDossierVersion", 
    "getHeader", 
    "getNewBinarySetBlockValues", 
    "getNewStaticSizeBlockValues", 
    "getRated7x7DossierDescr", 
    "getStaticSizeBlockRecordValues", 
    "getTankmanDossierDescr", 
    "getTankmanDossierVersion", 
    "getVehicleDossierDescr", 
    "getVehicleDossierVersion", 
    "partial", 
    "range", 
    "rated7x7DossierLayout", 
    "removeBlock", 
    "removeRecords", 
    "setBlockCompDescr", 
    "setStaticSizeBlockRecordValues", 
    "setVersion", 
    "singleton", 
    "struct", 
    "sys", 
    "time", 
    "tmanDossierLayout", 
    "typing", 
    "updateBinaryBlockRecords", 
    "updateDictRecords", 
    "updateStaticSizeBlockRecords", 
    "vehicleDossierLayout", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "xrange", 
    "zip"
  ]
}

### dossiers2.custom.builders.ACCOUNT_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.builders.ACCOUNT_DOSSIER_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.builders.AccountDossierVersionUpdater

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.AccountDossierVersionUpdater"
}

### dossiers2.custom.builders.BLOCK_SIZE_RECORD_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.builders.BinarySetDossierBlockBuilder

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

### dossiers2.custom.builders.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition

- Kind: method
- Signature: (self, valueNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockBuilder", 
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

### dossiers2.custom.builders.BinarySetDossierBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockBuilder", 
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

### dossiers2.custom.builders.BinarySetDossierBlockDescr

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

### dossiers2.custom.builders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.builders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.builders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.builders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack

- Kind: method
- Signature: (self, packedStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.builders.BinarySetDossierBlockDescr.add

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.builders.BinarySetDossierBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.builders.BinarySetDossierBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.builders.BinarySetDossierBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.builders.BinarySetDossierBlockDescr.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.builders.BinarySetDossierBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr", 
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

### dossiers2.custom.builders.CLAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.builders.CLAN_DOSSIER_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.builders.CLUB_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.builders.CLUB_DOSSIER_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.builders.Callable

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

### dossiers2.custom.builders.ClanDossierVersionUpdater

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.ClanDossierVersionUpdater"
}

### dossiers2.custom.builders.ClubDossierVersionUpdater

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.ClubDossierVersionUpdater"
}

### dossiers2.custom.builders.ComponentBinSerializer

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

### dossiers2.custom.builders.ComponentBinSerializer._ComponentBinSerializer__serialize

- Kind: method
- Signature: (self, value, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.ComponentBinSerializer", 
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

### dossiers2.custom.builders.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Kind: method
- Signature: (self, value, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.ComponentBinSerializer", 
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

### dossiers2.custom.builders.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.ComponentBinSerializer", 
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

### dossiers2.custom.builders.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.ComponentBinSerializer", 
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

### dossiers2.custom.builders.ComponentBinSerializer.serialize

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.ComponentBinSerializer", 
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

### dossiers2.custom.builders.DOSSIER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACCOUNT", 
    "CLAN", 
    "CLUB", 
    "FORTIFIED_REGIONS", 
    "RATED7X7", 
    "TANKMAN", 
    "VEHICLE"
  ], 
  "bases": []
}

### dossiers2.custom.builders.Dict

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

### dossiers2.custom.builders.DictBlockBuilder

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

### dossiers2.custom.builders.DictBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DictBlockBuilder", 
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

### dossiers2.custom.builders.DictDossierBlockDescr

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

### dossiers2.custom.builders.DictDossierBlockDescr._DictDossierBlockDescr__unpack

- Kind: method
- Signature: (self, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr", 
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

### dossiers2.custom.builders.DictDossierBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr", 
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

### dossiers2.custom.builders.DictDossierBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr", 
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

### dossiers2.custom.builders.DictDossierBlockDescr.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr", 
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

### dossiers2.custom.builders.DictDossierBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr", 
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

### dossiers2.custom.builders.DictDossierBlockDescr.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr", 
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

### dossiers2.custom.builders.DictDossierBlockDescr.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr", 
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

### dossiers2.custom.builders.DictDossierBlockDescr.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr", 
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

### dossiers2.custom.builders.DictDossierBlockDescr.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr", 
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

### dossiers2.custom.builders.DictDossierBlockDescr.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr", 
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

### dossiers2.custom.builders.DictDossierBlockDescr.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr", 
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

### dossiers2.custom.builders.DictDossierBlockDescr.setdefault

- Kind: method
- Signature: (self, key, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr", 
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

### dossiers2.custom.builders.DictDossierBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr", 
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

### dossiers2.custom.builders.DictDossierBlockDescr.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr", 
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

### dossiers2.custom.builders.DossierBlockDescrInterface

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

### dossiers2.custom.builders.DossierBlockDescrInterface.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DossierBlockDescrInterface", 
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

### dossiers2.custom.builders.DossierBlockDescrInterface.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DossierBlockDescrInterface", 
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

### dossiers2.custom.builders.DossierBlockDescrInterface.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DossierBlockDescrInterface", 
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

### dossiers2.custom.builders.DossierBlockDescrInterface.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DossierBlockDescrInterface", 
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

### dossiers2.custom.builders.DossierBuilder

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

### dossiers2.custom.builders.DossierBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DossierBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBuilder.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.DossierVersionUpdaterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "updateVersion"
  ], 
  "bases": [
    "VersionUpdater.VersionUpdaterBase"
  ]
}

### dossiers2.custom.builders.DossierVersionUpdaterBase.updateVersion

- Kind: method
- Signature: (self, currentVersion, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.DossierVersionUpdaterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentVersion", 
      "compDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/updaters.py", 
    "first_line": 7583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.IBlockBuilderWithRecordsLayout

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

### dossiers2.custom.builders.IBlockBuilderWithRecordsLayout.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.IBlockBuilderWithRecordsLayout", 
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

### dossiers2.custom.builders.Iterable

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

### dossiers2.custom.builders.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### dossiers2.custom.builders.LOG_ERROR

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

### dossiers2.custom.builders.List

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

### dossiers2.custom.builders.ListBlockBuilder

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

### dossiers2.custom.builders.ListBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.ListBlockBuilder", 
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

### dossiers2.custom.builders.ListDossierBlockDescr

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

### dossiers2.custom.builders.ListDossierBlockDescr._ListDossierBlockDescr__unpack

- Kind: method
- Signature: (self, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr", 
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

### dossiers2.custom.builders.ListDossierBlockDescr.append

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr", 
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

### dossiers2.custom.builders.ListDossierBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr", 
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

### dossiers2.custom.builders.ListDossierBlockDescr.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr", 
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

### dossiers2.custom.builders.ListDossierBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr", 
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

### dossiers2.custom.builders.ListDossierBlockDescr.extend

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr", 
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

### dossiers2.custom.builders.ListDossierBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr", 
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

### dossiers2.custom.builders.ListDossierBlockDescr.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr", 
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

### dossiers2.custom.builders.ListDossierBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr", 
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

### dossiers2.custom.builders.RATED7X7_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.builders.RATED7X7_DOSSIER_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.builders.Rated7x7DossierVersionUpdater

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.Rated7x7DossierVersionUpdater"
}

### dossiers2.custom.builders.SerializableBlockBuilder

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

### dossiers2.custom.builders.SerializableBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.SerializableBlockBuilder", 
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

### dossiers2.custom.builders.SerializableBlockDescr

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

### dossiers2.custom.builders.SerializableBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.SerializableBlockDescr", 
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

### dossiers2.custom.builders.SerializableBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.SerializableBlockDescr", 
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

### dossiers2.custom.builders.SerializableBlockDescr.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.SerializableBlockDescr", 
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

### dossiers2.custom.builders.SerializableBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.SerializableBlockDescr", 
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

### dossiers2.custom.builders.SerializableBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.SerializableBlockDescr", 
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

### dossiers2.custom.builders.SerializableComponent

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

### dossiers2.custom.builders.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.SerializableComponent", 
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

### dossiers2.custom.builders.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.SerializableComponent", 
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

### dossiers2.custom.builders.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.SerializableComponent", 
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

### dossiers2.custom.builders.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.SerializableComponent", 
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

### dossiers2.custom.builders.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.SerializableComponent", 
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

### dossiers2.custom.builders.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.SerializableComponent", 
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

### dossiers2.custom.builders.StaticDossierBlockDescr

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

### dossiers2.custom.builders.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.StaticDossierBlockDescr", 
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

### dossiers2.custom.builders.StaticDossierBlockDescr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.StaticDossierBlockDescr", 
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

### dossiers2.custom.builders.StaticDossierBlockDescr.expand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.StaticDossierBlockDescr", 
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

### dossiers2.custom.builders.StaticDossierBlockDescr.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.StaticDossierBlockDescr", 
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

### dossiers2.custom.builders.StaticDossierBlockDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.StaticDossierBlockDescr", 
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

### dossiers2.custom.builders.StaticDossierBlockDescr.updateDossierCompDescr

- Kind: method
- Signature: (self, dossierCompDescrArray, offset, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.StaticDossierBlockDescr", 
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

### dossiers2.custom.builders.StaticSizeBlockBuilder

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

### dossiers2.custom.builders.StaticSizeBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.StaticSizeBlockBuilder", 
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

### dossiers2.custom.builders.TANKMAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.builders.TANKMAN_DOSSIER_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.builders.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### dossiers2.custom.builders.TankmanDossierVersionUpdater

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.TankmanDossierVersionUpdater"
}

### dossiers2.custom.builders.Tuple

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

### dossiers2.custom.builders.Type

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

### dossiers2.custom.builders.VEHICLE_DOSSIER_MINIMAL_SUPPORTED_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.builders.VEHICLE_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.builders.VEHICLE_DOSSIER_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.builders.VERSION_RECORD_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.builders.VehicleDossierVersionUpdater

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.VehicleDossierVersionUpdater"
}

### dossiers2.custom.builders.VersionUpdaterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_VersionUpdaterBase__buildUpdaters", 
    "_VersionUpdaterBase__getUpdaters", 
    "_updateToLatestVersion", 
    "latestVersion"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.custom.builders.VersionUpdaterBase._VersionUpdaterBase__buildUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.VersionUpdaterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/VersionUpdater.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.VersionUpdaterBase._VersionUpdaterBase__getUpdaters

- Kind: method
- Signature: (self, startVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.VersionUpdaterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/VersionUpdater.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.VersionUpdaterBase._updateToLatestVersion

- Kind: method
- Signature: (self, versionOrGetter, checkerForCallback, logID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.VersionUpdaterBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "versionOrGetter", 
      "checkerForCallback", 
      "logID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/VersionUpdater.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### dossiers2.custom.builders.VersionUpdaterBase.latestVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.builders.VersionUpdaterBase"
}

### dossiers2.custom.builders._initializeNewDossier

- Kind: function
- Signature: (dossierType, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "dossierType", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/builders.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.addBlock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "blockFormat", 
      "blockValues"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.addRecords

- Kind: function
- Signature: (updateCtx, block, recordFormats, defaults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "recordFormats", 
      "defaults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.addSeasonRecord

- Kind: function
- Signature: (updateCtx, seasonKey, fields, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "updateCtx", 
      "seasonKey", 
      "fields", 
      "values"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/comp7_helpers.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.archiveCutSeasons

- Kind: function
- Signature: (archiveName, seasonsNumber, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "archiveName", 
      "seasonsNumber", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/comp7_helpers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.archiveMaxSeasons

- Kind: function
- Signature: (archiveName, seasonsNumber, ctx, maxSeasonsPacking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "archiveName", 
      "seasonsNumber", 
      "ctx", 
      "maxSeasonsPacking"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/comp7_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.archiveSeasons

- Kind: function
- Signature: (archiveName, seasonsNumber, ctx, seasonsPacking, seasonsNewPacking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "archiveName", 
      "seasonsNumber", 
      "ctx", 
      "seasonsPacking", 
      "seasonsNewPacking"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/comp7_helpers.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.array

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

### dossiers2.custom.builders.getAccountDossierDescr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBuilder.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getAccountDossierVersion

- Kind: function
- Signature: (dossierCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dossierCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/builders.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getBinarySetValue

- Kind: function
- Signature: (updateCtx, block, byteNum, bitNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "byteNum", 
      "bitNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getBlockCompDescr

- Kind: function
- Signature: (updateCtx, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "updateCtx", 
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getBlockSize

- Kind: function
- Signature: (updateCtx, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "updateCtx", 
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getClanDossierDescr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBuilder.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getClubDossierDescr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBuilder.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getDictBlockRecordValues

- Kind: function
- Signature: (updateCtx, block, keyFormat, valueFormat)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "keyFormat", 
      "valueFormat"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getDossierVersion

- Kind: function
- Signature: (dossierCompDescr, versionFormat, latestVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "dossierCompDescr", 
      "versionFormat", 
      "latestVersion"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/utils.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getHeader

- Kind: function
- Signature: (updateCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "updateCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getNewBinarySetBlockValues

- Kind: function
- Signature: (layout, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "layout", 
      "values"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getNewStaticSizeBlockValues

- Kind: function
- Signature: (layoutWithFormat, defaults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "layoutWithFormat", 
      "defaults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getRated7x7DossierDescr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBuilder.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getStaticSizeBlockRecordValues

- Kind: function
- Signature: (updateCtx, block, recordsPacking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "recordsPacking"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getTankmanDossierDescr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBuilder.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getTankmanDossierVersion

- Kind: function
- Signature: (dossierCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dossierCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/builders.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getVehicleDossierDescr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBuilder.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.getVehicleDossierVersion

- Kind: function
- Signature: (dossierCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dossierCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/builders.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.custom.builders.range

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

### dossiers2.custom.builders.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.range", 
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

### dossiers2.custom.builders.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.range", 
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

### dossiers2.custom.builders.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.builders.range", 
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

### dossiers2.custom.builders.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.builders.range"
}

### dossiers2.custom.builders.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.builders.range"
}

### dossiers2.custom.builders.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.builders.range"
}

### dossiers2.custom.builders.removeBlock

- Kind: function
- Signature: (updateCtx, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "updateCtx", 
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.removeRecords

- Kind: function
- Signature: (updateCtx, block, recordsPacking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "recordsPacking"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.setBlockCompDescr

- Kind: function
- Signature: (updateCtx, block, blockCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "blockCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.setStaticSizeBlockRecordValues

- Kind: function
- Signature: (updateCtx, block, recordsPacking, recordsValues)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "recordsPacking", 
      "recordsValues"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.setVersion

- Kind: function
- Signature: (updateCtx, version)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "updateCtx", 
      "version"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.singleton

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.updateBinaryBlockRecords

- Kind: function
- Signature: (updateCtx, block, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "records"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.updateDictRecords

- Kind: function
- Signature: (updateCtx, block, keyFormat, valueFormat, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "keyFormat", 
      "valueFormat", 
      "values"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.updateStaticSizeBlockRecords

- Kind: function
- Signature: (updateCtx, block, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "records"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.builders.viewitems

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

### dossiers2.custom.builders.viewvalues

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

### dossiers2.custom.builders.xrange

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

### dossiers2.custom.builders.zip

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

- dossiers2.custom.builders.BinarySetDossierBlockBuilder — DECLARES_METHOD → dossiers2.custom.builders.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockBuilder — DECLARES_METHOD → dossiers2.custom.builders.BinarySetDossierBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockBuilder — INHERITS → dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.builders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.BinarySetDossierBlockDescr.add (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.BinarySetDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.BinarySetDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.BinarySetDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.BinarySetDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.BinarySetDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.builders.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- dossiers2.custom.builders.ComponentBinSerializer — DECLARES_METHOD → dossiers2.custom.builders.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- dossiers2.custom.builders.ComponentBinSerializer — DECLARES_METHOD → dossiers2.custom.builders.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- dossiers2.custom.builders.ComponentBinSerializer — DECLARES_METHOD → dossiers2.custom.builders.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- dossiers2.custom.builders.ComponentBinSerializer — DECLARES_METHOD → dossiers2.custom.builders.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- dossiers2.custom.builders.ComponentBinSerializer — DECLARES_METHOD → dossiers2.custom.builders.ComponentBinSerializer.serialize (Runtime class dictionary)
- dossiers2.custom.builders.ComponentBinSerializer — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.DictBlockBuilder — DECLARES_METHOD → dossiers2.custom.builders.DictBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.builders.DictBlockBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.DictDossierBlockDescr._DictDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.DictDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.DictDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.DictDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.DictDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.DictDossierBlockDescr.items (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.DictDossierBlockDescr.iteritems (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.DictDossierBlockDescr.iterkeys (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.DictDossierBlockDescr.itervalues (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.DictDossierBlockDescr.keys (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.DictDossierBlockDescr.pop (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.DictDossierBlockDescr.setdefault (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.DictDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.DictDossierBlockDescr.values (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.builders.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- dossiers2.custom.builders.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- dossiers2.custom.builders.DossierBlockDescrInterface — DECLARES_METHOD → dossiers2.custom.builders.DossierBlockDescrInterface.clear (Runtime class dictionary)
- dossiers2.custom.builders.DossierBlockDescrInterface — DECLARES_METHOD → dossiers2.custom.builders.DossierBlockDescrInterface.expand (Runtime class dictionary)
- dossiers2.custom.builders.DossierBlockDescrInterface — DECLARES_METHOD → dossiers2.custom.builders.DossierBlockDescrInterface.getChanges (Runtime class dictionary)
- dossiers2.custom.builders.DossierBlockDescrInterface — DECLARES_METHOD → dossiers2.custom.builders.DossierBlockDescrInterface.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.builders.DossierBlockDescrInterface — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.DossierBuilder — DECLARES_METHOD → dossiers2.custom.builders.DossierBuilder.build (Runtime class dictionary)
- dossiers2.custom.builders.DossierBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.DossierVersionUpdaterBase — DECLARES_METHOD → dossiers2.custom.builders.DossierVersionUpdaterBase.updateVersion (Runtime class dictionary)
- dossiers2.custom.builders.DossierVersionUpdaterBase — INHERITS → VersionUpdater.VersionUpdaterBase (Runtime class __bases__)
- dossiers2.custom.builders.IBlockBuilderWithRecordsLayout — DECLARES_METHOD → dossiers2.custom.builders.IBlockBuilderWithRecordsLayout.build (Runtime class dictionary)
- dossiers2.custom.builders.IBlockBuilderWithRecordsLayout — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.Iterable — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- dossiers2.custom.builders.Iterable — INHERITS → typing.Generic (Runtime class __bases__)
- dossiers2.custom.builders.ListBlockBuilder — DECLARES_METHOD → dossiers2.custom.builders.ListBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.builders.ListBlockBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.ListDossierBlockDescr._ListDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.ListDossierBlockDescr.append (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.ListDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.ListDossierBlockDescr.count (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.ListDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.ListDossierBlockDescr.extend (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.ListDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.ListDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.ListDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.builders.List — INHERITS → __builtin__.list (Runtime class __bases__)
- dossiers2.custom.builders.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- dossiers2.custom.builders.SerializableBlockBuilder — DECLARES_METHOD → dossiers2.custom.builders.SerializableBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.builders.SerializableBlockBuilder — INHERITS → dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.builders.SerializableBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.SerializableBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.builders.SerializableBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.SerializableBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.builders.SerializableBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.SerializableBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.builders.SerializableBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.SerializableBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.builders.SerializableBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.SerializableBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.builders.SerializableBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.builders.SerializableComponent — DECLARES_METHOD → dossiers2.custom.builders.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- dossiers2.custom.builders.SerializableComponent — DECLARES_METHOD → dossiers2.custom.builders.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- dossiers2.custom.builders.SerializableComponent — DECLARES_METHOD → dossiers2.custom.builders.SerializableComponent.copy (Runtime class dictionary)
- dossiers2.custom.builders.SerializableComponent — DECLARES_METHOD → dossiers2.custom.builders.SerializableComponent.isFilled (Runtime class dictionary)
- dossiers2.custom.builders.SerializableComponent — DECLARES_METHOD → dossiers2.custom.builders.SerializableComponent.to_dict (Runtime class dictionary)
- dossiers2.custom.builders.SerializableComponent — DECLARES_METHOD → dossiers2.custom.builders.SerializableComponent.weak_eq (Runtime class dictionary)
- dossiers2.custom.builders.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking (Runtime class dictionary)
- dossiers2.custom.builders.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.StaticDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.builders.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.StaticDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.builders.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.StaticDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.builders.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.StaticDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.builders.StaticDossierBlockDescr — DECLARES_METHOD → dossiers2.custom.builders.StaticDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.builders.StaticDossierBlockDescr — INHERITS → dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.builders.StaticSizeBlockBuilder — DECLARES_METHOD → dossiers2.custom.builders.StaticSizeBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.builders.StaticSizeBlockBuilder — INHERITS → dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.builders.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- dossiers2.custom.builders.Type — INHERITS → typing.Generic (Runtime class __bases__)
- dossiers2.custom.builders.VersionUpdaterBase — DECLARES_METHOD → dossiers2.custom.builders.VersionUpdaterBase._VersionUpdaterBase__buildUpdaters (Runtime class dictionary)
- dossiers2.custom.builders.VersionUpdaterBase — DECLARES_METHOD → dossiers2.custom.builders.VersionUpdaterBase._VersionUpdaterBase__getUpdaters (Runtime class dictionary)
- dossiers2.custom.builders.VersionUpdaterBase — DECLARES_METHOD → dossiers2.custom.builders.VersionUpdaterBase._updateToLatestVersion (Runtime class dictionary)
- dossiers2.custom.builders.VersionUpdaterBase — DECLARES_PROPERTY → dossiers2.custom.builders.VersionUpdaterBase.latestVersion (Runtime property descriptor)
- dossiers2.custom.builders.VersionUpdaterBase — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.array — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.range — DECLARES_METHOD → dossiers2.custom.builders.range._newrange__getitem_slice (Runtime class dictionary)
- dossiers2.custom.builders.range — DECLARES_METHOD → dossiers2.custom.builders.range.count (Runtime class dictionary)
- dossiers2.custom.builders.range — DECLARES_METHOD → dossiers2.custom.builders.range.index (Runtime class dictionary)
- dossiers2.custom.builders.range — DECLARES_PROPERTY → dossiers2.custom.builders.range.start (Runtime property descriptor)
- dossiers2.custom.builders.range — DECLARES_PROPERTY → dossiers2.custom.builders.range.step (Runtime property descriptor)
- dossiers2.custom.builders.range — DECLARES_PROPERTY → dossiers2.custom.builders.range.stop (Runtime property descriptor)
- dossiers2.custom.builders.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- dossiers2.custom.builders.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders — EXPOSES_RUNTIME_INSTANCE → dossiers2.custom.updaters.AccountDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.builders — EXPOSES_RUNTIME_INSTANCE → dossiers2.custom.updaters.ClanDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.builders — EXPOSES_RUNTIME_INSTANCE → dossiers2.custom.updaters.ClubDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.builders — EXPOSES_RUNTIME_INSTANCE → dossiers2.custom.updaters.Rated7x7DossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.builders — EXPOSES_RUNTIME_INSTANCE → dossiers2.custom.updaters.TankmanDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.builders — EXPOSES_RUNTIME_INSTANCE → dossiers2.custom.updaters.VehicleDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.builders — IMPORTS → dossiers2 (Runtime module namespace reference)
- dossiers2.custom.builders — IMPORTS → struct (Runtime module namespace reference)
- dossiers2.custom.builders — IMPORTS → sys (Runtime module namespace reference)
- dossiers2.custom.builders — IMPORTS → time (Runtime module namespace reference)
- dossiers2.custom.builders — IMPORTS → typing (Runtime module namespace reference)
- dossiers2.custom.builders — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:14Z | runtime_introspection | Read-only REPL inventory: 168 symbols and 122 relationships.
