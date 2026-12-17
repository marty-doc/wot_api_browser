# battle_modifiers_ext.battle_modifier.modifier_filters runtime API

- Module: battle_modifiers_ext.battle_modifier.modifier_filters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:36Z
- Symbols: 137
- Resources: 0

## Runtime symbols

### battle_modifiers_ext.battle_modifier.modifier_filters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "Any", 
    "BattleParam", 
    "DEBUG_MODIFIERS", 
    "DataSection", 
    "DataType", 
    "DataTypeValidator", 
    "Dict", 
    "ERROR_TEMPLATE", 
    "LOG_DEBUG", 
    "List", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "ModificationNode", 
    "ModificationTree", 
    "ModifierRestriction", 
    "NodeType", 
    "Optional", 
    "ROLE_LABEL_TO_TYPE", 
    "ROLE_TYPE_TO_LABEL", 
    "Serializable", 
    "ShellKind", 
    "SoftException", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Union", 
    "UseType", 
    "VEHICLE_CLASSES", 
    "absolute_import", 
    "createLevelTag", 
    "getValueLimiter", 
    "modifier_appliers", 
    "modifier_readers", 
    "parseLevelTag", 
    "readRestrictions", 
    "viewitems", 
    "viewvalues"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initFromConfig", 
    "dataType", 
    "isHashable", 
    "maxValue", 
    "minValue", 
    "readClientData", 
    "readDataType", 
    "readDomain", 
    "readId", 
    "readScope", 
    "validators"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_params.BaseBattleParam"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam._initFromConfig

- Kind: method
- Signature: (self, config, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam.isHashable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam.readClientData

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam.readDataType

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam.readDomain

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam.readId

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam.readScope

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DEBUG_MODIFIERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "asBinary", 
    "asBlob", 
    "asBool", 
    "asFloat", 
    "asInt", 
    "asInt64", 
    "asMatrix", 
    "asString", 
    "asVector2", 
    "asVector3", 
    "asVector4", 
    "asWideString", 
    "child", 
    "childName", 
    "cleanName", 
    "copy", 
    "copyToZip", 
    "createSection", 
    "createSectionFromString", 
    "deleteSection", 
    "getFirstIndex", 
    "has_key", 
    "insertSection", 
    "isAttribute", 
    "isNameClean", 
    "items", 
    "keys", 
    "name", 
    "parentSection", 
    "readBlob", 
    "readBool", 
    "readFloat", 
    "readFloats", 
    "readInt", 
    "readInt64", 
    "readInts", 
    "readMatrix", 
    "readString", 
    "readStrings", 
    "readVector2", 
    "readVector2s", 
    "readVector3", 
    "readVector3s", 
    "readVector4", 
    "readVector4s", 
    "readWideString", 
    "readWideStrings", 
    "references", 
    "rootSection", 
    "save", 
    "values", 
    "write", 
    "writeBlob", 
    "writeBool", 
    "writeFloat", 
    "writeFloats", 
    "writeInt", 
    "writeInt64", 
    "writeInts", 
    "writeMatrix", 
    "writeString", 
    "writeStrings", 
    "writeVector2", 
    "writeVector2s", 
    "writeVector3", 
    "writeVector3s", 
    "writeVector4", 
    "writeWideString", 
    "writeWideStrings", 
    "writewriteVector4sBlob"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asBinary

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asBlob

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asBool

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asFloat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asInt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asInt64

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asVector2

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asVector3

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asVector4

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asWideString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.child

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

child(self: ResMgr.DataSection, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "child(self: ResMgr.DataSection, arg0: int) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.childName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

childName(self: ResMgr.DataSection, arg0: int) -> unicode


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "childName(self: ResMgr.DataSection, arg0: int) -> unicode\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.cleanName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cleanName(self: ResMgr.DataSection) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cleanName(self: ResMgr.DataSection) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.copy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.copyToZip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

copyToZip(self: ResMgr.DataSection) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "copyToZip(self: ResMgr.DataSection) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.createSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createSection(self: ResMgr.DataSection, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createSection(self: ResMgr.DataSection, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.createSectionFromString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.deleteSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.getFirstIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.has_key

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

has_key(self: ResMgr.DataSection, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "has_key(self: ResMgr.DataSection, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.insertSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.isAttribute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.isNameClean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isNameClean(self: ResMgr.DataSection) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isNameClean(self: ResMgr.DataSection) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "items(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

keys(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "keys(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.parentSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readFloats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readInt64

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readInts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readVector2s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readVector3s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readVector4s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readWideString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readWideStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.references

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.rootSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.save

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

save(self: ResMgr.DataSection, path: unicode = u'') -> bool


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "save(self: ResMgr.DataSection, path: unicode = u'') -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.values

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

values(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "values(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeFloats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeInt64

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeInts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeVector2s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeVector3s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeWideString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeWideStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writewriteVector4sBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "DICT", 
    "FLOAT", 
    "HASHABLE_DICT", 
    "HASHABLE_TYPES", 
    "ID_TO_NAME", 
    "INT", 
    "NAMES", 
    "NAME_TO_ID", 
    "STRING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataTypeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_readConfig", 
    "_validate"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataTypeValidator._readConfig

- Kind: method
- Signature: (self, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataTypeValidator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.DataTypeValidator._validate

- Kind: method
- Signature: (self, modificationNode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.DataTypeValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modificationNode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.Dict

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

### battle_modifiers_ext.battle_modifier.modifier_filters.ERROR_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.LOG_DEBUG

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

### battle_modifiers_ext.battle_modifier.modifier_filters.List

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

### battle_modifiers_ext.battle_modifier.modifier_filters.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ModificationNode__applyRestrictions", 
    "_ModificationNode__descr", 
    "_ModificationNode__id", 
    "_ModificationNode__makeDescr", 
    "_ModificationNode__makeId", 
    "_ModificationNode__readUseType", 
    "_ModificationNode__readValue", 
    "_ModificationNode__setLimits", 
    "_ModificationNode__valueLimiter", 
    "_initFromConfig", 
    "_initFromDescr", 
    "descr", 
    "id", 
    "maxValue", 
    "minValue", 
    "param", 
    "useType", 
    "value"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode._ModificationNode__applyRestrictions

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode._ModificationNode__makeDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode._ModificationNode__makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode._ModificationNode__readUseType

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode._ModificationNode__readValue

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode._ModificationNode__setLimits

- Kind: method
- Signature: (self, minValue, maxValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "minValue", 
      "maxValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode._initFromConfig

- Kind: method
- Signature: (self, config, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode.descr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_ModificationTree__descr", 
    "_ModificationTree__id", 
    "_ModificationTree__makeId", 
    "_ModificationTree__parseRootNode", 
    "_ModificationTree__parseShellNode", 
    "_ModificationTree__parseVehicleNode", 
    "_ModificationTree__readModificationNode", 
    "_ModificationTree__readNodes", 
    "_ModificationTree__readRootNode", 
    "_ModificationTree__readShellFilterKeys", 
    "_ModificationTree__readShellNode", 
    "_ModificationTree__readVehicleFilterKeys", 
    "_ModificationTree__readVehicleNode", 
    "_ModificationTree__retrieveModificationNode", 
    "_initFromConfig", 
    "_initFromDescr", 
    "descr", 
    "id", 
    "nodes", 
    "param"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__parseRootNode

- Kind: method
- Signature: (self, descr, accDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descr", 
      "accDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__parseShellNode

- Kind: method
- Signature: (self, descr, accDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descr", 
      "accDict"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__parseVehicleNode

- Kind: method
- Signature: (self, descr, accDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descr", 
      "accDict"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__readModificationNode

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__readNodes

- Kind: method
- Signature: (self, config, nodeType, accDict, accDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "config", 
      "nodeType", 
      "accDict", 
      "accDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__readRootNode

- Kind: method
- Signature: (self, config, accDict, accDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "config", 
      "accDict", 
      "accDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__readShellFilterKeys

- Kind: method
- Signature: (self, config, isImproved)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "isImproved"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__readShellNode

- Kind: method
- Signature: (self, config, accDict, accDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "config", 
      "accDict", 
      "accDescr"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__readVehicleFilterKeys

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__readVehicleNode

- Kind: method
- Signature: (self, config, accDict, accDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "config", 
      "accDict", 
      "accDescr"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__retrieveModificationNode

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._initFromConfig

- Kind: method
- Signature: (self, config, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree.descr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ModifierRestriction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "ID_TO_NAME", 
    "LIMITS", 
    "MAX", 
    "MIN", 
    "NAMES", 
    "NAME_TO_ID", 
    "USE_TYPES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_filters.NodeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ROOT", 
    "SHELL", 
    "SUPPORTED_DOMAINS", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_filters.Serializable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initFromConfig", 
    "_initFromDescr", 
    "descr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_filters.Serializable._initFromConfig

- Kind: method
- Signature: (self, source, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.Serializable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_helpers.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.Serializable._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.Serializable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_helpers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.Serializable.descr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.Serializable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_helpers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ShellKind

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL_IMPROVED", 
    "ALL_KEY", 
    "ALL_REGULAR", 
    "IMPROVED_POSTFIX", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_filters.ShellKind.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_filters.ShellKind", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "shellDescr", 
      "withGold"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/constants_ext.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.SoftException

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

### battle_modifiers_ext.battle_modifier.modifier_filters.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.battle_modifier.modifier_filters.Tuple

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

### battle_modifiers_ext.battle_modifier.modifier_filters.UseType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ADD", 
    "ALL", 
    "ALL_WITH_UNDEFINED", 
    "DIMENSIONAL_TYPES", 
    "ID_TO_NAME", 
    "MUL", 
    "NAMES", 
    "NAME_TO_ID", 
    "NON_DIMENSIONAL_TYPES", 
    "UNDEFINED", 
    "VAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_filters.createLevelTag

- Kind: function
- Signature: (level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_helpers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.getValueLimiter

- Kind: function
- Signature: (minValue, maxValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "minValue", 
      "maxValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.parseLevelTag

- Kind: function
- Signature: (levelTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "levelTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_helpers.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.readRestrictions

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "config", 
      "paramId", 
      "allowedRestrictions"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_filters.viewitems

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

### battle_modifiers_ext.battle_modifier.modifier_filters.viewvalues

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

- battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam.isHashable (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam.readClientData (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam.readDataType (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam.readDomain (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam.readId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam.readScope (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.BattleParam — INHERITS → battle_modifiers_ext.battle_params.BaseBattleParam (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.child (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.childName (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.cleanName (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.copy (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.copyToZip (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.createSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.createSectionFromString (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.deleteSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.getFirstIndex (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.has_key (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.insertSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.isNameClean (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.items (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.keys (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.parentSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readBlob (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readBool (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readFloat (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readFloats (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readInt (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readInt64 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readInts (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readMatrix (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readString (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readStrings (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readVector2 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readVector2s (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readVector3 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readVector3s (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readVector4 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readVector4s (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readWideString (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.readWideStrings (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.rootSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.save (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.values (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.write (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeBlob (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeBool (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeFloat (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeFloats (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeInt (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeInt64 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeInts (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeMatrix (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeString (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeStrings (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeVector2 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeVector2s (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeVector3 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeVector3s (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeVector4 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeWideString (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writeWideStrings (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.writewriteVector4sBlob (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asBinary (Runtime property descriptor)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asBlob (Runtime property descriptor)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asBool (Runtime property descriptor)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asFloat (Runtime property descriptor)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asInt (Runtime property descriptor)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asInt64 (Runtime property descriptor)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asMatrix (Runtime property descriptor)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asString (Runtime property descriptor)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asVector2 (Runtime property descriptor)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asVector3 (Runtime property descriptor)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asVector4 (Runtime property descriptor)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.asWideString (Runtime property descriptor)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.isAttribute (Runtime property descriptor)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.name (Runtime property descriptor)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifier.modifier_filters.DataSection.references (Runtime property descriptor)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataSection — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataTypeValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataTypeValidator._readConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataTypeValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.DataTypeValidator._validate (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataTypeValidator — INHERITS → battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters.DataType — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters.List — INHERITS → __builtin__.list (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode._ModificationNode__applyRestrictions (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode._ModificationNode__makeDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode._ModificationNode__makeId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode._ModificationNode__readUseType (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode._ModificationNode__readValue (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode._ModificationNode__setLimits (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode.id (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationNode — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__makeId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__parseRootNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__parseShellNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__parseVehicleNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__readModificationNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__readNodes (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__readRootNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__readShellFilterKeys (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__readShellNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__readVehicleFilterKeys (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__readVehicleNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._ModificationTree__retrieveModificationNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree.id (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModificationTree — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters.ModifierRestriction — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters.NodeType — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters.Serializable — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.Serializable._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.Serializable — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.Serializable._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.Serializable — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.Serializable.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.Serializable — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters.ShellKind — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_filters.ShellKind.get (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_filters.ShellKind — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters.UseType — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_filters — IMPORTS → battle_modifiers_ext.battle_modifier.modifier_appliers (Runtime module namespace reference)
- battle_modifiers_ext.battle_modifier.modifier_filters — IMPORTS → battle_modifiers_ext.battle_modifier.modifier_readers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:36Z | runtime_introspection | Read-only REPL inventory: 137 symbols and 128 relationships.
