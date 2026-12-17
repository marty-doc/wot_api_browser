# items.components.supply_slot_categories runtime API

- Module: items.components.supply_slot_categories
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:14Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### items.components.supply_slot_categories

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "Any", 
    "AttrsOperation", 
    "CategoriesHolder", 
    "DataSection", 
    "Dict", 
    "LOG_CODEPOINT_WARNING", 
    "LevelsFactor", 
    "List", 
    "Optional", 
    "Set", 
    "SlotCategories", 
    "SoftException", 
    "SupplySlotFactorLevels", 
    "SupplySlotFilter", 
    "Tuple", 
    "_xml", 
    "absolute_import"
  ]
}

### items.components.supply_slot_categories.AttrsOperation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ADD", 
    "ALL", 
    "MUL", 
    "_DEFAULT_VALUES", 
    "_OPERATIONS", 
    "updateDictWithAttribute"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.supply_slot_categories.AttrsOperation.updateDictWithAttribute

- Kind: method
- Signature: (attrsDict, attrName, opType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.AttrsOperation", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "attrsDict", 
      "attrName", 
      "opType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slot_categories.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slot_categories.CategoriesHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "categories", 
    "checkIntersection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.supply_slot_categories.CategoriesHolder.checkIntersection

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.CategoriesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slot_categories.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slot_categories.DataSection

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

### items.components.supply_slot_categories.DataSection.asBinary

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slot_categories.DataSection"
}

### items.components.supply_slot_categories.DataSection.asBlob

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slot_categories.DataSection"
}

### items.components.supply_slot_categories.DataSection.asBool

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slot_categories.DataSection"
}

### items.components.supply_slot_categories.DataSection.asFloat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slot_categories.DataSection"
}

### items.components.supply_slot_categories.DataSection.asInt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slot_categories.DataSection"
}

### items.components.supply_slot_categories.DataSection.asInt64

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slot_categories.DataSection"
}

### items.components.supply_slot_categories.DataSection.asMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slot_categories.DataSection"
}

### items.components.supply_slot_categories.DataSection.asString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slot_categories.DataSection"
}

### items.components.supply_slot_categories.DataSection.asVector2

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slot_categories.DataSection"
}

### items.components.supply_slot_categories.DataSection.asVector3

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slot_categories.DataSection"
}

### items.components.supply_slot_categories.DataSection.asVector4

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slot_categories.DataSection"
}

### items.components.supply_slot_categories.DataSection.asWideString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slot_categories.DataSection"
}

### items.components.supply_slot_categories.DataSection.child

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

child(self: ResMgr.DataSection, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "child(self: ResMgr.DataSection, arg0: int) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.childName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

childName(self: ResMgr.DataSection, arg0: int) -> unicode


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "childName(self: ResMgr.DataSection, arg0: int) -> unicode\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.cleanName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cleanName(self: ResMgr.DataSection) -> int


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cleanName(self: ResMgr.DataSection) -> int\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.copy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.copyToZip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

copyToZip(self: ResMgr.DataSection) -> tuple


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "copyToZip(self: ResMgr.DataSection) -> tuple\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.createSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createSection(self: ResMgr.DataSection, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createSection(self: ResMgr.DataSection, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.createSectionFromString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.deleteSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.getFirstIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.has_key

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

has_key(self: ResMgr.DataSection, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "has_key(self: ResMgr.DataSection, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.insertSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.isAttribute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slot_categories.DataSection"
}

### items.components.supply_slot_categories.DataSection.isNameClean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isNameClean(self: ResMgr.DataSection) -> int


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isNameClean(self: ResMgr.DataSection) -> int\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "items(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

keys(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "keys(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slot_categories.DataSection"
}

### items.components.supply_slot_categories.DataSection.parentSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readFloats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readInt64

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readInts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readVector2s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readVector3s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readVector4s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readWideString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.readWideStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.references

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slot_categories.DataSection"
}

### items.components.supply_slot_categories.DataSection.rootSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.save

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

save(self: ResMgr.DataSection, path: unicode = u'') -> bool


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "save(self: ResMgr.DataSection, path: unicode = u'') -> bool\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.values

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

values(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "values(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeFloats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeInt64

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeInts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeVector2s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeVector3s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeWideString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writeWideStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.DataSection.writewriteVector4sBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None


Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slot_categories.Dict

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

### items.components.supply_slot_categories.LOG_CODEPOINT_WARNING

- Kind: function
- Signature: (*kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.components.supply_slot_categories.LevelsFactor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readFactorValues", 
    "applyLevelToAttrsDict", 
    "getActiveValue", 
    "opType", 
    "readLevelsFactor", 
    "readTypelessLevelsFactor", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.supply_slot_categories.LevelsFactor._readFactorValues

- Kind: method
- Signature: (xmlCtx, section, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.LevelsFactor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "sectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slot_categories.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slot_categories.LevelsFactor.applyLevelToAttrsDict

- Kind: method
- Signature: (self, level, attrsDict, attrName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.LevelsFactor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "level", 
      "attrsDict", 
      "attrName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slot_categories.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slot_categories.LevelsFactor.getActiveValue

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.LevelsFactor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slot_categories.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slot_categories.LevelsFactor.readLevelsFactor

- Kind: method
- Signature: (xmlCtx, factorSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.LevelsFactor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "factorSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slot_categories.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slot_categories.LevelsFactor.readTypelessLevelsFactor

- Kind: method
- Signature: (xmlCtx, factorSection, factorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.LevelsFactor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "factorSection", 
      "factorName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slot_categories.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slot_categories.List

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

### items.components.supply_slot_categories.Set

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
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### items.components.supply_slot_categories.SlotCategories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.supply_slot_categories.SoftException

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

### items.components.supply_slot_categories.SupplySlotFactorLevels

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "IMPROVED", 
    "REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.supply_slot_categories.SupplySlotFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "defineActiveValuesLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.supply_slot_categories.SupplySlotFilter.defineActiveValuesLevel

- Kind: method
- Signature: (slotCategories, supplyCategories)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slot_categories.SupplySlotFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slotCategories", 
      "supplyCategories"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slot_categories.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slot_categories.Tuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.supply_slot_categories.AttrsOperation — DECLARES_METHOD → items.components.supply_slot_categories.AttrsOperation.updateDictWithAttribute (Runtime class dictionary)
- items.components.supply_slot_categories.AttrsOperation — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.supply_slot_categories.CategoriesHolder — DECLARES_METHOD → items.components.supply_slot_categories.CategoriesHolder.checkIntersection (Runtime class dictionary)
- items.components.supply_slot_categories.CategoriesHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.child (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.childName (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.cleanName (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.copy (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.copyToZip (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.createSection (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.createSectionFromString (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.deleteSection (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.getFirstIndex (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.has_key (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.insertSection (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.isNameClean (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.items (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.keys (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.parentSection (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readBlob (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readBool (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readFloat (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readFloats (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readInt (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readInt64 (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readInts (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readMatrix (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readString (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readStrings (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readVector2 (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readVector2s (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readVector3 (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readVector3s (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readVector4 (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readVector4s (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readWideString (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.readWideStrings (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.rootSection (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.save (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.values (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.write (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeBlob (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeBool (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeFloat (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeFloats (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeInt (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeInt64 (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeInts (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeMatrix (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeString (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeStrings (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeVector2 (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeVector2s (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeVector3 (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeVector3s (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeVector4 (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeWideString (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writeWideStrings (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_METHOD → items.components.supply_slot_categories.DataSection.writewriteVector4sBlob (Runtime class dictionary)
- items.components.supply_slot_categories.DataSection — DECLARES_PROPERTY → items.components.supply_slot_categories.DataSection.asBinary (Runtime property descriptor)
- items.components.supply_slot_categories.DataSection — DECLARES_PROPERTY → items.components.supply_slot_categories.DataSection.asBlob (Runtime property descriptor)
- items.components.supply_slot_categories.DataSection — DECLARES_PROPERTY → items.components.supply_slot_categories.DataSection.asBool (Runtime property descriptor)
- items.components.supply_slot_categories.DataSection — DECLARES_PROPERTY → items.components.supply_slot_categories.DataSection.asFloat (Runtime property descriptor)
- items.components.supply_slot_categories.DataSection — DECLARES_PROPERTY → items.components.supply_slot_categories.DataSection.asInt (Runtime property descriptor)
- items.components.supply_slot_categories.DataSection — DECLARES_PROPERTY → items.components.supply_slot_categories.DataSection.asInt64 (Runtime property descriptor)
- items.components.supply_slot_categories.DataSection — DECLARES_PROPERTY → items.components.supply_slot_categories.DataSection.asMatrix (Runtime property descriptor)
- items.components.supply_slot_categories.DataSection — DECLARES_PROPERTY → items.components.supply_slot_categories.DataSection.asString (Runtime property descriptor)
- items.components.supply_slot_categories.DataSection — DECLARES_PROPERTY → items.components.supply_slot_categories.DataSection.asVector2 (Runtime property descriptor)
- items.components.supply_slot_categories.DataSection — DECLARES_PROPERTY → items.components.supply_slot_categories.DataSection.asVector3 (Runtime property descriptor)
- items.components.supply_slot_categories.DataSection — DECLARES_PROPERTY → items.components.supply_slot_categories.DataSection.asVector4 (Runtime property descriptor)
- items.components.supply_slot_categories.DataSection — DECLARES_PROPERTY → items.components.supply_slot_categories.DataSection.asWideString (Runtime property descriptor)
- items.components.supply_slot_categories.DataSection — DECLARES_PROPERTY → items.components.supply_slot_categories.DataSection.isAttribute (Runtime property descriptor)
- items.components.supply_slot_categories.DataSection — DECLARES_PROPERTY → items.components.supply_slot_categories.DataSection.name (Runtime property descriptor)
- items.components.supply_slot_categories.DataSection — DECLARES_PROPERTY → items.components.supply_slot_categories.DataSection.references (Runtime property descriptor)
- items.components.supply_slot_categories.DataSection — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- items.components.supply_slot_categories.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.components.supply_slot_categories.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.components.supply_slot_categories.LevelsFactor — DECLARES_METHOD → items.components.supply_slot_categories.LevelsFactor._readFactorValues (Runtime class dictionary)
- items.components.supply_slot_categories.LevelsFactor — DECLARES_METHOD → items.components.supply_slot_categories.LevelsFactor.applyLevelToAttrsDict (Runtime class dictionary)
- items.components.supply_slot_categories.LevelsFactor — DECLARES_METHOD → items.components.supply_slot_categories.LevelsFactor.getActiveValue (Runtime class dictionary)
- items.components.supply_slot_categories.LevelsFactor — DECLARES_METHOD → items.components.supply_slot_categories.LevelsFactor.readLevelsFactor (Runtime class dictionary)
- items.components.supply_slot_categories.LevelsFactor — DECLARES_METHOD → items.components.supply_slot_categories.LevelsFactor.readTypelessLevelsFactor (Runtime class dictionary)
- items.components.supply_slot_categories.LevelsFactor — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.supply_slot_categories.List — INHERITS → __builtin__.list (Runtime class __bases__)
- items.components.supply_slot_categories.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- items.components.supply_slot_categories.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- items.components.supply_slot_categories.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- items.components.supply_slot_categories.SlotCategories — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.supply_slot_categories.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.components.supply_slot_categories.SupplySlotFactorLevels — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.supply_slot_categories.SupplySlotFilter — DECLARES_METHOD → items.components.supply_slot_categories.SupplySlotFilter.defineActiveValuesLevel (Runtime class dictionary)
- items.components.supply_slot_categories.SupplySlotFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.supply_slot_categories.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.supply_slot_categories — IMPORTS → items._xml (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:14Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 94 relationships.
