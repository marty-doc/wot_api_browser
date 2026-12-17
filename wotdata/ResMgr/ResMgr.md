# ResMgr runtime API

- Module: ResMgr
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:29Z
- Symbols: 104
- Resources: 0

## Runtime symbols

### ResMgr

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "DataSection", 
    "DistributionLevel", 
    "DistributionLevel::CEF", 
    "DistributionLevel::DEFAULT", 
    "DistributionLevel::HD_TEXTURES", 
    "DistributionLevel::INCOMPLETE", 
    "DistributionLevel::MAX_LEVEL", 
    "DistributionLevel::SANDBOX", 
    "DistributionLevel::SD_TEXTURES", 
    "DistributionLevel::TUTORIAL", 
    "ResMgrImportHook", 
    "ResMgrImportLoader", 
    "ResTblStruct", 
    "ResourceTable", 
    "activeContentType", 
    "appDirectory", 
    "findFirstPathOccurrence", 
    "getFilename", 
    "isDir", 
    "isFile", 
    "localise", 
    "openSection", 
    "purge", 
    "readDirectory", 
    "resolveToAbsolutePath", 
    "save"
  ]
}

### ResMgr.DataSection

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

### ResMgr.DataSection.asBinary

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ResMgr.DataSection"
}

### ResMgr.DataSection.asBlob

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ResMgr.DataSection"
}

### ResMgr.DataSection.asBool

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ResMgr.DataSection"
}

### ResMgr.DataSection.asFloat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ResMgr.DataSection"
}

### ResMgr.DataSection.asInt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ResMgr.DataSection"
}

### ResMgr.DataSection.asInt64

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ResMgr.DataSection"
}

### ResMgr.DataSection.asMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ResMgr.DataSection"
}

### ResMgr.DataSection.asString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ResMgr.DataSection"
}

### ResMgr.DataSection.asVector2

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ResMgr.DataSection"
}

### ResMgr.DataSection.asVector3

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ResMgr.DataSection"
}

### ResMgr.DataSection.asVector4

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ResMgr.DataSection"
}

### ResMgr.DataSection.asWideString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ResMgr.DataSection"
}

### ResMgr.DataSection.child

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

child(self: ResMgr.DataSection, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "child(self: ResMgr.DataSection, arg0: int) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.childName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

childName(self: ResMgr.DataSection, arg0: int) -> unicode


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "childName(self: ResMgr.DataSection, arg0: int) -> unicode\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.cleanName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cleanName(self: ResMgr.DataSection) -> int


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cleanName(self: ResMgr.DataSection) -> int\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.copy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.copyToZip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

copyToZip(self: ResMgr.DataSection) -> tuple


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "copyToZip(self: ResMgr.DataSection) -> tuple\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.createSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createSection(self: ResMgr.DataSection, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createSection(self: ResMgr.DataSection, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.createSectionFromString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.deleteSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.getFirstIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.has_key

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

has_key(self: ResMgr.DataSection, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "has_key(self: ResMgr.DataSection, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.insertSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.isAttribute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ResMgr.DataSection"
}

### ResMgr.DataSection.isNameClean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isNameClean(self: ResMgr.DataSection) -> int


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isNameClean(self: ResMgr.DataSection) -> int\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "items(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

keys(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "keys(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ResMgr.DataSection"
}

### ResMgr.DataSection.parentSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readFloats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readInt64

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readInts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readVector2s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readVector3s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readVector4s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readWideString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.readWideStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.references

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ResMgr.DataSection"
}

### ResMgr.DataSection.rootSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.save

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

save(self: ResMgr.DataSection, path: unicode = u'') -> bool


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "save(self: ResMgr.DataSection, path: unicode = u'') -> bool\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.values

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

values(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "values(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeFloats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeInt64

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeInts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeVector2s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeVector3s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeWideString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writeWideStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DataSection.writewriteVector4sBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None


Attributes JSON:
{
  "owner_class": "ResMgr.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None\n", 
    "kind": "native_callable"
  }
}

### ResMgr.DistributionLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  DistributionLevel::DEFAULT

  DistributionLevel::TUTORIAL

  DistributionLevel::SANDBOX

  DistributionLevel::HD_TEXTURES

  DistributionLevel::CEF

  DistributionLevel::MAX_LEVEL

  DistributionLevel::SD_TEXTURES

  DistributionLevel::INCOMPLETE

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DistributionLevel::CEF", 
    "DistributionLevel::DEFAULT", 
    "DistributionLevel::HD_TEXTURES", 
    "DistributionLevel::INCOMPLETE", 
    "DistributionLevel::MAX_LEVEL", 
    "DistributionLevel::SANDBOX", 
    "DistributionLevel::SD_TEXTURES", 
    "DistributionLevel::TUTORIAL", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### ResMgr.DistributionLevel.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ResMgr.DistributionLevel"
}

### ResMgr.ResMgrImportHook

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getImporter"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### ResMgr.ResMgrImportHook.getImporter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getImporter(self: ResMgr.ResMgrImportHook, arg0: unicode) -> BW::PyResMgrImportLoader


Attributes JSON:
{
  "owner_class": "ResMgr.ResMgrImportHook", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getImporter(self: ResMgr.ResMgrImportHook, arg0: unicode) -> BW::PyResMgrImportLoader\n", 
    "kind": "native_callable"
  }
}

### ResMgr.ResMgrImportLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "find_module", 
    "load_module", 
    "path"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### ResMgr.ResMgrImportLoader.find_module

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

find_module(self: ResMgr.ResMgrImportLoader, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.ResMgrImportLoader", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "find_module(self: ResMgr.ResMgrImportLoader, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.ResMgrImportLoader.load_module

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

load_module(self: ResMgr.ResMgrImportLoader, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.ResMgrImportLoader", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "load_module(self: ResMgr.ResMgrImportLoader, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.ResMgrImportLoader.path

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ResMgr.ResMgrImportLoader"
}

### ResMgr.ResTblStruct

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### ResMgr.ResTblStruct.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: ResMgr.ResTblStruct, key: unicode, defVal: object = None) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "ResMgr.ResTblStruct", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "get(self: ResMgr.ResTblStruct, key: unicode, defVal: object = None) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### ResMgr.ResourceTable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "at", 
    "index", 
    "indexOfKey", 
    "key", 
    "keyOfIndex", 
    "link", 
    "sub", 
    "unlink", 
    "value"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### ResMgr.ResourceTable.at

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

at(self: ResMgr.ResourceTable, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.ResourceTable", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "at(self: ResMgr.ResourceTable, arg0: int) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.ResourceTable.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ResMgr.ResourceTable"
}

### ResMgr.ResourceTable.indexOfKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

indexOfKey(self: ResMgr.ResourceTable, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "ResMgr.ResourceTable", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "indexOfKey(self: ResMgr.ResourceTable, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### ResMgr.ResourceTable.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ResMgr.ResourceTable"
}

### ResMgr.ResourceTable.keyOfIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

keyOfIndex(self: ResMgr.ResourceTable, arg0: int) -> unicode


Attributes JSON:
{
  "owner_class": "ResMgr.ResourceTable", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "keyOfIndex(self: ResMgr.ResourceTable, arg0: int) -> unicode\n", 
    "kind": "native_callable"
  }
}

### ResMgr.ResourceTable.link

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

link(self: ResMgr.ResourceTable, updateFn: function, callNow: bool = True) -> bool


Attributes JSON:
{
  "owner_class": "ResMgr.ResourceTable", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "link(self: ResMgr.ResourceTable, updateFn: function, callNow: bool = True) -> bool\n", 
    "kind": "native_callable"
  }
}

### ResMgr.ResourceTable.sub

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

sub(self: ResMgr.ResourceTable, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "ResMgr.ResourceTable", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "sub(self: ResMgr.ResourceTable, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### ResMgr.ResourceTable.unlink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unlink(self: ResMgr.ResourceTable, arg0: function, arg1: bool) -> bool


Attributes JSON:
{
  "owner_class": "ResMgr.ResourceTable", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unlink(self: ResMgr.ResourceTable, arg0: function, arg1: bool) -> bool\n", 
    "kind": "native_callable"
  }
}

### ResMgr.ResourceTable.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ResMgr.ResourceTable"
}

### ResMgr.activeContentType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

activeContentType() -> ResMgr.DistributionLevel


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "activeContentType() -> ResMgr.DistributionLevel\n", 
    "kind": "native_callable"
  }
}

### ResMgr.appDirectory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

appDirectory(*args, **kwargs)
Overloaded function.

1. appDirectory() -> unicode

2. appDirectory() -> unicode


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "appDirectory(*args, **kwargs)\nOverloaded function.\n\n1. appDirectory() -> unicode\n\n2. appDirectory() -> unicode\n", 
    "kind": "native_callable"
  }
}

### ResMgr.findFirstPathOccurrence

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

findFirstPathOccurrence(path: unicode, extensionsOnly: bool = False) -> unicode


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "findFirstPathOccurrence(path: unicode, extensionsOnly: bool = False) -> unicode\n", 
    "kind": "native_callable"
  }
}

### ResMgr.getFilename

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getFilename(arg0: unicode) -> unicode


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getFilename(arg0: unicode) -> unicode\n", 
    "kind": "native_callable"
  }
}

### ResMgr.isDir

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isDir(arg0: unicode) -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isDir(arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### ResMgr.isFile

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isFile(arg0: unicode) -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isFile(arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### ResMgr.localise

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

localise(arg0: Tuple[unicode, unicode, unicode, unicode, unicode, unicode, unicode, unicode]) -> unicode


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "localise(arg0: Tuple[unicode, unicode, unicode, unicode, unicode, unicode, unicode, unicode]) -> unicode\n", 
    "kind": "native_callable"
  }
}

### ResMgr.openSection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

openSection(resourceID: unicode, makeNewSection: bool = False) -> ResMgr.DataSection


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "openSection(resourceID: unicode, makeNewSection: bool = False) -> ResMgr.DataSection\n", 
    "kind": "native_callable"
  }
}

### ResMgr.purge

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

purge(resourceID: unicode, recurse: bool = False) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "purge(resourceID: unicode, recurse: bool = False) -> None\n", 
    "kind": "native_callable"
  }
}

### ResMgr.readDirectory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

readDirectory(arg0: unicode) -> BW::ScriptList


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "readDirectory(arg0: unicode) -> BW::ScriptList\n", 
    "kind": "native_callable"
  }
}

### ResMgr.resolveToAbsolutePath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

resolveToAbsolutePath(arg0: unicode) -> unicode


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "resolveToAbsolutePath(arg0: unicode) -> unicode\n", 
    "kind": "native_callable"
  }
}

### ResMgr.save

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

save(arg0: unicode) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "save(arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.child (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.childName (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.cleanName (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.copy (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.copyToZip (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.createSection (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.createSectionFromString (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.deleteSection (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.getFirstIndex (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.has_key (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.insertSection (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.isNameClean (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.items (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.keys (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.parentSection (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readBlob (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readBool (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readFloat (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readFloats (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readInt (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readInt64 (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readInts (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readMatrix (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readString (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readStrings (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readVector2 (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readVector2s (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readVector3 (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readVector3s (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readVector4 (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readVector4s (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readWideString (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.readWideStrings (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.rootSection (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.save (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.values (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.write (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeBlob (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeBool (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeFloat (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeFloats (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeInt (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeInt64 (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeInts (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeMatrix (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeString (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeStrings (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeVector2 (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeVector2s (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeVector3 (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeVector3s (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeVector4 (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeWideString (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writeWideStrings (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_METHOD → ResMgr.DataSection.writewriteVector4sBlob (Runtime class dictionary)
- ResMgr.DataSection — DECLARES_PROPERTY → ResMgr.DataSection.asBinary (Runtime property descriptor)
- ResMgr.DataSection — DECLARES_PROPERTY → ResMgr.DataSection.asBlob (Runtime property descriptor)
- ResMgr.DataSection — DECLARES_PROPERTY → ResMgr.DataSection.asBool (Runtime property descriptor)
- ResMgr.DataSection — DECLARES_PROPERTY → ResMgr.DataSection.asFloat (Runtime property descriptor)
- ResMgr.DataSection — DECLARES_PROPERTY → ResMgr.DataSection.asInt (Runtime property descriptor)
- ResMgr.DataSection — DECLARES_PROPERTY → ResMgr.DataSection.asInt64 (Runtime property descriptor)
- ResMgr.DataSection — DECLARES_PROPERTY → ResMgr.DataSection.asMatrix (Runtime property descriptor)
- ResMgr.DataSection — DECLARES_PROPERTY → ResMgr.DataSection.asString (Runtime property descriptor)
- ResMgr.DataSection — DECLARES_PROPERTY → ResMgr.DataSection.asVector2 (Runtime property descriptor)
- ResMgr.DataSection — DECLARES_PROPERTY → ResMgr.DataSection.asVector3 (Runtime property descriptor)
- ResMgr.DataSection — DECLARES_PROPERTY → ResMgr.DataSection.asVector4 (Runtime property descriptor)
- ResMgr.DataSection — DECLARES_PROPERTY → ResMgr.DataSection.asWideString (Runtime property descriptor)
- ResMgr.DataSection — DECLARES_PROPERTY → ResMgr.DataSection.isAttribute (Runtime property descriptor)
- ResMgr.DataSection — DECLARES_PROPERTY → ResMgr.DataSection.name (Runtime property descriptor)
- ResMgr.DataSection — DECLARES_PROPERTY → ResMgr.DataSection.references (Runtime property descriptor)
- ResMgr.DataSection — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- ResMgr.DistributionLevel — DECLARES_PROPERTY → ResMgr.DistributionLevel.name (Runtime property descriptor)
- ResMgr.DistributionLevel — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- ResMgr.ResMgrImportHook — DECLARES_METHOD → ResMgr.ResMgrImportHook.getImporter (Runtime class dictionary)
- ResMgr.ResMgrImportHook — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- ResMgr.ResMgrImportLoader — DECLARES_METHOD → ResMgr.ResMgrImportLoader.find_module (Runtime class dictionary)
- ResMgr.ResMgrImportLoader — DECLARES_METHOD → ResMgr.ResMgrImportLoader.load_module (Runtime class dictionary)
- ResMgr.ResMgrImportLoader — DECLARES_PROPERTY → ResMgr.ResMgrImportLoader.path (Runtime property descriptor)
- ResMgr.ResMgrImportLoader — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- ResMgr.ResTblStruct — DECLARES_METHOD → ResMgr.ResTblStruct.get (Runtime class dictionary)
- ResMgr.ResTblStruct — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- ResMgr.ResourceTable — DECLARES_METHOD → ResMgr.ResourceTable.at (Runtime class dictionary)
- ResMgr.ResourceTable — DECLARES_METHOD → ResMgr.ResourceTable.indexOfKey (Runtime class dictionary)
- ResMgr.ResourceTable — DECLARES_METHOD → ResMgr.ResourceTable.keyOfIndex (Runtime class dictionary)
- ResMgr.ResourceTable — DECLARES_METHOD → ResMgr.ResourceTable.link (Runtime class dictionary)
- ResMgr.ResourceTable — DECLARES_METHOD → ResMgr.ResourceTable.sub (Runtime class dictionary)
- ResMgr.ResourceTable — DECLARES_METHOD → ResMgr.ResourceTable.unlink (Runtime class dictionary)
- ResMgr.ResourceTable — DECLARES_PROPERTY → ResMgr.ResourceTable.index (Runtime property descriptor)
- ResMgr.ResourceTable — DECLARES_PROPERTY → ResMgr.ResourceTable.key (Runtime property descriptor)
- ResMgr.ResourceTable — DECLARES_PROPERTY → ResMgr.ResourceTable.value (Runtime property descriptor)
- ResMgr.ResourceTable — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:29Z | runtime_introspection | Read-only REPL inventory: 104 symbols and 91 relationships.
