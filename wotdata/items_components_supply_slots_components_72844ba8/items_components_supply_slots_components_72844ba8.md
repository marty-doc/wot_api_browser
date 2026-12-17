# items.components.supply_slots_components runtime API

- Module: items.components.supply_slots_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:15Z
- Symbols: 130
- Resources: 0

## Runtime symbols

### items.components.supply_slots_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "Any", 
    "BasicItem", 
    "CategoriesHolder", 
    "DataSection", 
    "Dict", 
    "EQUIPMENT_TYPES", 
    "EpicEquipmentSlot", 
    "EquipmentSlot", 
    "ITEM_TYPES", 
    "NONE_INDEX", 
    "Optional", 
    "OptionalDeviceSlot", 
    "ResMgr", 
    "Set", 
    "ShellSlot", 
    "SlotCategories", 
    "SoftException", 
    "SupplySlot", 
    "SupplySlotsCache", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Type", 
    "WeakMixin", 
    "_ITEM_TYPE_TO_SLOT_TYPE", 
    "absolute_import", 
    "getItemByCompactDescr", 
    "getSlotByItemTypeName", 
    "importClass", 
    "makeIntCompactDescrByID", 
    "parseIntCompactDescr", 
    "vehicles", 
    "viewitems"
  ]
}

### items.components.supply_slots_components.BasicItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_getDescription", 
    "compactDescr", 
    "copy", 
    "description", 
    "i18n", 
    "id", 
    "itemTypeName", 
    "longDescriptionSpecial", 
    "name", 
    "shortDescriptionSpecial", 
    "shortUserString", 
    "tags", 
    "typeID", 
    "userString"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

### items.components.supply_slots_components.BasicItem._getDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.BasicItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/basic_item.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.BasicItem.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.BasicItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/basic_item.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.BasicItem.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.BasicItem"
}

### items.components.supply_slots_components.BasicItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.BasicItem"
}

### items.components.supply_slots_components.BasicItem.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.BasicItem"
}

### items.components.supply_slots_components.BasicItem.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.BasicItem"
}

### items.components.supply_slots_components.BasicItem.shortUserString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.BasicItem"
}

### items.components.supply_slots_components.BasicItem.userString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.BasicItem"
}

### items.components.supply_slots_components.CategoriesHolder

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

### items.components.supply_slots_components.CategoriesHolder.checkIntersection

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.CategoriesHolder", 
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

### items.components.supply_slots_components.DataSection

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

### items.components.supply_slots_components.DataSection.asBinary

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

### items.components.supply_slots_components.DataSection.asBlob

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

### items.components.supply_slots_components.DataSection.asBool

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

### items.components.supply_slots_components.DataSection.asFloat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

### items.components.supply_slots_components.DataSection.asInt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

### items.components.supply_slots_components.DataSection.asInt64

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

### items.components.supply_slots_components.DataSection.asMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

### items.components.supply_slots_components.DataSection.asString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

### items.components.supply_slots_components.DataSection.asVector2

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

### items.components.supply_slots_components.DataSection.asVector3

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

### items.components.supply_slots_components.DataSection.asVector4

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

### items.components.supply_slots_components.DataSection.asWideString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

### items.components.supply_slots_components.DataSection.child

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

child(self: ResMgr.DataSection, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "child(self: ResMgr.DataSection, arg0: int) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.childName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

childName(self: ResMgr.DataSection, arg0: int) -> unicode


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "childName(self: ResMgr.DataSection, arg0: int) -> unicode\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.cleanName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cleanName(self: ResMgr.DataSection) -> int


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cleanName(self: ResMgr.DataSection) -> int\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.copy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.copyToZip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

copyToZip(self: ResMgr.DataSection) -> tuple


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "copyToZip(self: ResMgr.DataSection) -> tuple\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.createSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createSection(self: ResMgr.DataSection, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createSection(self: ResMgr.DataSection, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.createSectionFromString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.deleteSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.getFirstIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.has_key

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

has_key(self: ResMgr.DataSection, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "has_key(self: ResMgr.DataSection, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.insertSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.isAttribute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

### items.components.supply_slots_components.DataSection.isNameClean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isNameClean(self: ResMgr.DataSection) -> int


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isNameClean(self: ResMgr.DataSection) -> int\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "items(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

keys(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "keys(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

### items.components.supply_slots_components.DataSection.parentSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readFloats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readInt64

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readInts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readVector2s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readVector3s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readVector4s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readWideString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.readWideStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.references

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

### items.components.supply_slots_components.DataSection.rootSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.save

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

save(self: ResMgr.DataSection, path: unicode = u'') -> bool


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "save(self: ResMgr.DataSection, path: unicode = u'') -> bool\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.values

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

values(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "values(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeFloats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeInt64

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeInts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeVector2s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeVector3s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeWideString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writeWideStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.DataSection.writewriteVector4sBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None


Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None\n", 
    "kind": "native_callable"
  }
}

### items.components.supply_slots_components.Dict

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

### items.components.supply_slots_components.EQUIPMENT_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

### items.components.supply_slots_components.EpicEquipmentSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FL_AVATAR_TAGS", 
    "JOINING_TAGS", 
    "_checkSlotCompatibility", 
    "fromEquipmentSlot"
  ], 
  "bases": [
    "WeakMixin.WeakMixin"
  ]
}

### items.components.supply_slots_components.EpicEquipmentSlot._checkSlotCompatibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.EpicEquipmentSlot", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "parsedCompDescr", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.EpicEquipmentSlot.fromEquipmentSlot

- Kind: method
- Signature: (cls, equipmentSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.EpicEquipmentSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "equipmentSlot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.EquipmentSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_checkSlotCompatibility", 
    "_readMeta", 
    "equipmentType", 
    "getSubType", 
    "itemType"
  ], 
  "bases": [
    "items.components.supply_slots_components.SupplySlot"
  ]
}

### items.components.supply_slots_components.EquipmentSlot._checkSlotCompatibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.EquipmentSlot", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "parsedCompDescr", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.EquipmentSlot._readMeta

- Kind: method
- Signature: (self, metaSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.EquipmentSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "metaSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.EquipmentSlot.getSubType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.EquipmentSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### items.components.supply_slots_components.NONE_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.supply_slots_components.OptionalDeviceSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "itemType"
  ], 
  "bases": [
    "items.components.supply_slots_components.SupplySlot"
  ]
}

### items.components.supply_slots_components.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.supply_slots_components.ResMgr.addToCache

- Kind: method
- Signature: (ftPath, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ftPath", 
      "xml"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.ResMgr.findFirstPathOccurrence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filePath", 
      "extensionsOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.ResMgr.isInCache

- Kind: method
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.ResMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.ResMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "filepath", 
      "createIfMissing"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "resourceID", 
      "recurse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.Set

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

### items.components.supply_slots_components.ShellSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "itemType"
  ], 
  "bases": [
    "items.components.supply_slots_components.SupplySlot"
  ]
}

### items.components.supply_slots_components.SlotCategories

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

### items.components.supply_slots_components.SoftException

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

### items.components.supply_slots_components.SupplySlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_checkSlotCompatibility", 
    "_readMeta", 
    "checkSlotCompatibility", 
    "getSubType", 
    "initSlot", 
    "itemType", 
    "makeCompactDescr", 
    "parseCompactDescr", 
    "readFromSection", 
    "slotID", 
    "tags"
  ], 
  "bases": [
    "items.components.supply_slot_categories.CategoriesHolder"
  ]
}

### items.components.supply_slots_components.SupplySlot._checkSlotCompatibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.SupplySlot", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "parsedCompDescr", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.SupplySlot._readMeta

- Kind: method
- Signature: (self, metaSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.SupplySlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "metaSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.SupplySlot.checkSlotCompatibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.SupplySlot", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compDescr", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.SupplySlot.getSubType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.SupplySlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.SupplySlot.initSlot

- Kind: method
- Signature: (slotSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.SupplySlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "slotSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.SupplySlot.makeCompactDescr

- Kind: method
- Signature: (itemTypeID, idxWithinItemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.SupplySlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemTypeID", 
      "idxWithinItemType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.SupplySlot.parseCompactDescr

- Kind: method
- Signature: (compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.SupplySlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.SupplySlot.readFromSection

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.SupplySlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.SupplySlotsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SupplySlotsCache__categories", 
    "_SupplySlotsCache__slotDescrs", 
    "categories", 
    "getSlotDescr", 
    "getSlotDescrsByTags", 
    "readCacheFromFile", 
    "slotDescrs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.supply_slots_components.SupplySlotsCache.categories

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.SupplySlotsCache"
}

### items.components.supply_slots_components.SupplySlotsCache.getSlotDescr

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.SupplySlotsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.SupplySlotsCache.getSlotDescrsByTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.SupplySlotsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itags", 
      "etags"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.SupplySlotsCache.readCacheFromFile

- Kind: method
- Signature: (self, xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.supply_slots_components.SupplySlotsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xmlPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.SupplySlotsCache.slotDescrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.SupplySlotsCache"
}

### items.components.supply_slots_components.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.supply_slots_components.Tuple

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

### items.components.supply_slots_components.Type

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

### items.components.supply_slots_components.WeakMixin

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

### items.components.supply_slots_components.getItemByCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.getSlotByItemTypeName

- Kind: function
- Signature: (itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/supply_slots_components.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.importClass

- Kind: function
- Signature: (classPath, defaultMod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "classPath", 
      "defaultMod"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.makeIntCompactDescrByID

- Kind: function
- Signature: (itemTypeName, nationID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "itemTypeName", 
      "nationID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.supply_slots_components.viewitems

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

- items.components.supply_slots_components.BasicItem — DECLARES_METHOD → items.components.supply_slots_components.BasicItem._getDescription (Runtime class dictionary)
- items.components.supply_slots_components.BasicItem — DECLARES_METHOD → items.components.supply_slots_components.BasicItem.copy (Runtime class dictionary)
- items.components.supply_slots_components.BasicItem — DECLARES_PROPERTY → items.components.supply_slots_components.BasicItem.description (Runtime property descriptor)
- items.components.supply_slots_components.BasicItem — DECLARES_PROPERTY → items.components.supply_slots_components.BasicItem.itemTypeName (Runtime property descriptor)
- items.components.supply_slots_components.BasicItem — DECLARES_PROPERTY → items.components.supply_slots_components.BasicItem.longDescriptionSpecial (Runtime property descriptor)
- items.components.supply_slots_components.BasicItem — DECLARES_PROPERTY → items.components.supply_slots_components.BasicItem.shortDescriptionSpecial (Runtime property descriptor)
- items.components.supply_slots_components.BasicItem — DECLARES_PROPERTY → items.components.supply_slots_components.BasicItem.shortUserString (Runtime property descriptor)
- items.components.supply_slots_components.BasicItem — DECLARES_PROPERTY → items.components.supply_slots_components.BasicItem.userString (Runtime property descriptor)
- items.components.supply_slots_components.BasicItem — INHERITS → items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.components.supply_slots_components.CategoriesHolder — DECLARES_METHOD → items.components.supply_slots_components.CategoriesHolder.checkIntersection (Runtime class dictionary)
- items.components.supply_slots_components.CategoriesHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.child (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.childName (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.cleanName (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.copy (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.copyToZip (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.createSection (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.createSectionFromString (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.deleteSection (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.getFirstIndex (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.has_key (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.insertSection (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.isNameClean (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.items (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.keys (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.parentSection (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readBlob (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readBool (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readFloat (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readFloats (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readInt (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readInt64 (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readInts (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readMatrix (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readString (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readStrings (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readVector2 (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readVector2s (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readVector3 (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readVector3s (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readVector4 (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readVector4s (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readWideString (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.readWideStrings (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.rootSection (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.save (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.values (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.write (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeBlob (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeBool (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeFloat (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeFloats (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeInt (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeInt64 (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeInts (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeMatrix (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeString (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeStrings (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeVector2 (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeVector2s (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeVector3 (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeVector3s (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeVector4 (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeWideString (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writeWideStrings (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_METHOD → items.components.supply_slots_components.DataSection.writewriteVector4sBlob (Runtime class dictionary)
- items.components.supply_slots_components.DataSection — DECLARES_PROPERTY → items.components.supply_slots_components.DataSection.asBinary (Runtime property descriptor)
- items.components.supply_slots_components.DataSection — DECLARES_PROPERTY → items.components.supply_slots_components.DataSection.asBlob (Runtime property descriptor)
- items.components.supply_slots_components.DataSection — DECLARES_PROPERTY → items.components.supply_slots_components.DataSection.asBool (Runtime property descriptor)
- items.components.supply_slots_components.DataSection — DECLARES_PROPERTY → items.components.supply_slots_components.DataSection.asFloat (Runtime property descriptor)
- items.components.supply_slots_components.DataSection — DECLARES_PROPERTY → items.components.supply_slots_components.DataSection.asInt (Runtime property descriptor)
- items.components.supply_slots_components.DataSection — DECLARES_PROPERTY → items.components.supply_slots_components.DataSection.asInt64 (Runtime property descriptor)
- items.components.supply_slots_components.DataSection — DECLARES_PROPERTY → items.components.supply_slots_components.DataSection.asMatrix (Runtime property descriptor)
- items.components.supply_slots_components.DataSection — DECLARES_PROPERTY → items.components.supply_slots_components.DataSection.asString (Runtime property descriptor)
- items.components.supply_slots_components.DataSection — DECLARES_PROPERTY → items.components.supply_slots_components.DataSection.asVector2 (Runtime property descriptor)
- items.components.supply_slots_components.DataSection — DECLARES_PROPERTY → items.components.supply_slots_components.DataSection.asVector3 (Runtime property descriptor)
- items.components.supply_slots_components.DataSection — DECLARES_PROPERTY → items.components.supply_slots_components.DataSection.asVector4 (Runtime property descriptor)
- items.components.supply_slots_components.DataSection — DECLARES_PROPERTY → items.components.supply_slots_components.DataSection.asWideString (Runtime property descriptor)
- items.components.supply_slots_components.DataSection — DECLARES_PROPERTY → items.components.supply_slots_components.DataSection.isAttribute (Runtime property descriptor)
- items.components.supply_slots_components.DataSection — DECLARES_PROPERTY → items.components.supply_slots_components.DataSection.name (Runtime property descriptor)
- items.components.supply_slots_components.DataSection — DECLARES_PROPERTY → items.components.supply_slots_components.DataSection.references (Runtime property descriptor)
- items.components.supply_slots_components.DataSection — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- items.components.supply_slots_components.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.components.supply_slots_components.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.components.supply_slots_components.EpicEquipmentSlot — DECLARES_METHOD → items.components.supply_slots_components.EpicEquipmentSlot._checkSlotCompatibility (Runtime class dictionary)
- items.components.supply_slots_components.EpicEquipmentSlot — DECLARES_METHOD → items.components.supply_slots_components.EpicEquipmentSlot.fromEquipmentSlot (Runtime class dictionary)
- items.components.supply_slots_components.EpicEquipmentSlot — INHERITS → WeakMixin.WeakMixin (Runtime class __bases__)
- items.components.supply_slots_components.EquipmentSlot — DECLARES_METHOD → items.components.supply_slots_components.EquipmentSlot._checkSlotCompatibility (Runtime class dictionary)
- items.components.supply_slots_components.EquipmentSlot — DECLARES_METHOD → items.components.supply_slots_components.EquipmentSlot._readMeta (Runtime class dictionary)
- items.components.supply_slots_components.EquipmentSlot — DECLARES_METHOD → items.components.supply_slots_components.EquipmentSlot.getSubType (Runtime class dictionary)
- items.components.supply_slots_components.EquipmentSlot — INHERITS → items.components.supply_slots_components.SupplySlot (Runtime class __bases__)
- items.components.supply_slots_components.OptionalDeviceSlot — INHERITS → items.components.supply_slots_components.SupplySlot (Runtime class __bases__)
- items.components.supply_slots_components.ResMgr — DECLARES_METHOD → items.components.supply_slots_components.ResMgr.addToCache (Runtime class dictionary)
- items.components.supply_slots_components.ResMgr — DECLARES_METHOD → items.components.supply_slots_components.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- items.components.supply_slots_components.ResMgr — DECLARES_METHOD → items.components.supply_slots_components.ResMgr.isInCache (Runtime class dictionary)
- items.components.supply_slots_components.ResMgr — DECLARES_METHOD → items.components.supply_slots_components.ResMgr.openSection (Runtime class dictionary)
- items.components.supply_slots_components.ResMgr — DECLARES_METHOD → items.components.supply_slots_components.ResMgr.purge (Runtime class dictionary)
- items.components.supply_slots_components.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.supply_slots_components.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- items.components.supply_slots_components.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- items.components.supply_slots_components.ShellSlot — INHERITS → items.components.supply_slots_components.SupplySlot (Runtime class __bases__)
- items.components.supply_slots_components.SlotCategories — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.supply_slots_components.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.components.supply_slots_components.SupplySlotsCache — DECLARES_METHOD → items.components.supply_slots_components.SupplySlotsCache.getSlotDescr (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlotsCache — DECLARES_METHOD → items.components.supply_slots_components.SupplySlotsCache.getSlotDescrsByTags (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlotsCache — DECLARES_METHOD → items.components.supply_slots_components.SupplySlotsCache.readCacheFromFile (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlotsCache — DECLARES_PROPERTY → items.components.supply_slots_components.SupplySlotsCache.categories (Runtime property descriptor)
- items.components.supply_slots_components.SupplySlotsCache — DECLARES_PROPERTY → items.components.supply_slots_components.SupplySlotsCache.slotDescrs (Runtime property descriptor)
- items.components.supply_slots_components.SupplySlotsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.supply_slots_components.SupplySlot — DECLARES_METHOD → items.components.supply_slots_components.SupplySlot._checkSlotCompatibility (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlot — DECLARES_METHOD → items.components.supply_slots_components.SupplySlot._readMeta (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlot — DECLARES_METHOD → items.components.supply_slots_components.SupplySlot.checkSlotCompatibility (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlot — DECLARES_METHOD → items.components.supply_slots_components.SupplySlot.getSubType (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlot — DECLARES_METHOD → items.components.supply_slots_components.SupplySlot.initSlot (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlot — DECLARES_METHOD → items.components.supply_slots_components.SupplySlot.makeCompactDescr (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlot — DECLARES_METHOD → items.components.supply_slots_components.SupplySlot.parseCompactDescr (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlot — DECLARES_METHOD → items.components.supply_slots_components.SupplySlot.readFromSection (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlot — INHERITS → items.components.supply_slot_categories.CategoriesHolder (Runtime class __bases__)
- items.components.supply_slots_components.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.supply_slots_components.Type — INHERITS → typing.Generic (Runtime class __bases__)
- items.components.supply_slots_components.WeakMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.supply_slots_components — EXPOSES_RUNTIME_INSTANCE → items.EQUIPMENT_TYPES (Instance found in module global namespace)
- items.components.supply_slots_components — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- items.components.supply_slots_components — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:15Z | runtime_introspection | Read-only REPL inventory: 130 symbols and 124 relationships.
