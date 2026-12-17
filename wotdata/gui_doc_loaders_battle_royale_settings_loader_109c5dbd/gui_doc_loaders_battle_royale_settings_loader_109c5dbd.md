# gui.doc_loaders.battle_royale_settings_loader runtime API

- Module: gui.doc_loaders.battle_royale_settings_loader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:58Z
- Symbols: 165
- Resources: 0

## Runtime symbols

### gui.doc_loaders.battle_royale_settings_loader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "DataSection", 
    "ModuleData", 
    "ParamTypes", 
    "R", 
    "VehicleProperties", 
    "_AirdropSettings", 
    "_BATTLE_ROYALE_CONFIG_XML_PATH", 
    "_BATTLE_ROYALE_SETTINGS", 
    "_BRSettings", 
    "_MarkerLifetimeSettings", 
    "_PriorityParameter", 
    "_RadarSettings", 
    "_SoundsSettings", 
    "_SpawnSettings", 
    "_TechTreeSettings", 
    "_getModuleText", 
    "_logger", 
    "_readBattleRoyaleSettings", 
    "_readConstModuleParams", 
    "_readMarkerSettings", 
    "_readModuleParams", 
    "_readRadarSettings", 
    "_readSoundSettings", 
    "_readSpawnSettings", 
    "_readTechTreeSettings", 
    "_readVehicleProperties", 
    "absolute_import", 
    "backport", 
    "getBattleRoyaleSettings", 
    "getTreeModuleHeader", 
    "getTreeModuleIcon", 
    "getTreeModuleSettings", 
    "getTreeVehicleParams", 
    "getVehicleProperties", 
    "logging", 
    "namedtuple", 
    "reloadBattleRoyaleSettings", 
    "resource_helper", 
    "typing"
  ]
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection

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

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asBinary

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asBlob

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asBool

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asFloat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asInt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asInt64

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asVector2

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asVector3

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asVector4

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asWideString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.child

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

child(self: ResMgr.DataSection, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "child(self: ResMgr.DataSection, arg0: int) -> object\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.childName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

childName(self: ResMgr.DataSection, arg0: int) -> unicode


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "childName(self: ResMgr.DataSection, arg0: int) -> unicode\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.cleanName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cleanName(self: ResMgr.DataSection) -> int


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cleanName(self: ResMgr.DataSection) -> int\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.copy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.copyToZip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

copyToZip(self: ResMgr.DataSection) -> tuple


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "copyToZip(self: ResMgr.DataSection) -> tuple\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.createSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createSection(self: ResMgr.DataSection, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createSection(self: ResMgr.DataSection, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.createSectionFromString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.deleteSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.getFirstIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.has_key

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

has_key(self: ResMgr.DataSection, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "has_key(self: ResMgr.DataSection, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.insertSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.isAttribute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.isNameClean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isNameClean(self: ResMgr.DataSection) -> int


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isNameClean(self: ResMgr.DataSection) -> int\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "items(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

keys(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "keys(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.parentSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readFloats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readInt64

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readInts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector2s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector3s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector4s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readWideString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readWideStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.references

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.rootSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.save

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

save(self: ResMgr.DataSection, path: unicode = u'') -> bool


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "save(self: ResMgr.DataSection, path: unicode = u'') -> bool\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.values

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

values(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "values(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeFloats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeInt64

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeInts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector2s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector3s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeWideString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeWideStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writewriteVector4sBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None


Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.doc_loaders.battle_royale_settings_loader.ModuleData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ModuleData(titleText, icon, deltaParams, priorityParams, params, constParams)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "constParams", 
    "deltaParams", 
    "icon", 
    "params", 
    "priorityParams", 
    "titleText"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.doc_loaders.battle_royale_settings_loader.ModuleData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader.ModuleData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ModuleData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader.ModuleData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ModuleData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.doc_loaders.battle_royale_settings_loader.ModuleData.constParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData"
}

### gui.doc_loaders.battle_royale_settings_loader.ModuleData.deltaParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData"
}

### gui.doc_loaders.battle_royale_settings_loader.ModuleData.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData"
}

### gui.doc_loaders.battle_royale_settings_loader.ModuleData.params

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData"
}

### gui.doc_loaders.battle_royale_settings_loader.ModuleData.priorityParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData"
}

### gui.doc_loaders.battle_royale_settings_loader.ModuleData.titleText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData"
}

### gui.doc_loaders.battle_royale_settings_loader.ParamTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CONST", 
    "DELTA", 
    "SIMPLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleProperties(difficulty, survivability, mobility, damage, spotting)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "damage", 
    "difficulty", 
    "mobility", 
    "spotting", 
    "survivability"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.VehicleProperties", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleProperties object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.VehicleProperties", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleProperties object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.VehicleProperties", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.damage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.VehicleProperties"
}

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.difficulty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.VehicleProperties"
}

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.mobility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.VehicleProperties"
}

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.spotting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.VehicleProperties"
}

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.survivability

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.VehicleProperties"
}

### gui.doc_loaders.battle_royale_settings_loader._AirdropSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_AirdropSettings(marker,)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "marker"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.doc_loaders.battle_royale_settings_loader._AirdropSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._AirdropSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._AirdropSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _AirdropSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._AirdropSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._AirdropSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _AirdropSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._AirdropSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.doc_loaders.battle_royale_settings_loader._AirdropSettings.marker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._AirdropSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._BATTLE_ROYALE_CONFIG_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.battle_royale_settings_loader._BATTLE_ROYALE_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.doc_loaders.battle_royale_settings_loader._BRSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_BRSettings(radar, detector, spawn, techTree, vehicleProperties, upgradeAttentionTime, observerBotMarkersVisibilityDistance, sounds)

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "detector", 
    "observerBotMarkersVisibilityDistance", 
    "radar", 
    "sounds", 
    "spawn", 
    "techTree", 
    "upgradeAttentionTime", 
    "vehicleProperties"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.doc_loaders.battle_royale_settings_loader._BRSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._BRSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _BRSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._BRSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _BRSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.doc_loaders.battle_royale_settings_loader._BRSettings.detector

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._BRSettings.observerBotMarkersVisibilityDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._BRSettings.radar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._BRSettings.sounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._BRSettings.spawn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._BRSettings.techTree

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._BRSettings.upgradeAttentionTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._BRSettings.vehicleProperties

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_MarkerLifetimeSettings(fadeIn, fadeOut, lifeTime)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "fadeIn", 
    "fadeOut", 
    "lifeTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _MarkerLifetimeSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _MarkerLifetimeSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings.fadeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings.fadeOut

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings.lifeTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._PriorityParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PriorityParameter(name, type)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.doc_loaders.battle_royale_settings_loader._PriorityParameter._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._PriorityParameter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._PriorityParameter._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PriorityParameter object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._PriorityParameter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._PriorityParameter._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PriorityParameter object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._PriorityParameter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.doc_loaders.battle_royale_settings_loader._PriorityParameter.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._PriorityParameter"
}

### gui.doc_loaders.battle_royale_settings_loader._PriorityParameter.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._PriorityParameter"
}

### gui.doc_loaders.battle_royale_settings_loader._RadarSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_RadarSettings(marker,)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "marker"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.doc_loaders.battle_royale_settings_loader._RadarSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._RadarSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._RadarSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _RadarSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._RadarSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._RadarSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _RadarSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._RadarSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.doc_loaders.battle_royale_settings_loader._RadarSettings.marker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._RadarSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._SoundsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_SoundsSettings(finalEnemiesCount, middleAverageLevel)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "finalEnemiesCount", 
    "middleAverageLevel"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.doc_loaders.battle_royale_settings_loader._SoundsSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SoundsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._SoundsSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _SoundsSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SoundsSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._SoundsSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _SoundsSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SoundsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.doc_loaders.battle_royale_settings_loader._SoundsSettings.finalEnemiesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SoundsSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._SoundsSettings.middleAverageLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SoundsSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._SpawnSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_SpawnSettings(selectEndingSoonTime,)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "selectEndingSoonTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.doc_loaders.battle_royale_settings_loader._SpawnSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SpawnSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._SpawnSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _SpawnSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SpawnSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._SpawnSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _SpawnSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SpawnSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.doc_loaders.battle_royale_settings_loader._SpawnSettings.selectEndingSoonTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SpawnSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_TechTreeSettings(modules, vehicleParams)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "modules", 
    "vehicleParams"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _TechTreeSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _TechTreeSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings.vehicleParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings"
}

### gui.doc_loaders.battle_royale_settings_loader._getModuleText

- Kind: function
- Signature: (txtPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "txtPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.doc_loaders.battle_royale_settings_loader._readBattleRoyaleSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._readConstModuleParams

- Kind: function
- Signature: (section, priorityParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "priorityParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._readMarkerSettings

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._readModuleParams

- Kind: function
- Signature: (section, priorityParams, paramTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "section", 
      "priorityParams", 
      "paramTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._readRadarSettings

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._readSoundSettings

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._readSpawnSettings

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._readTechTreeSettings

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader._readVehicleProperties

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader.getBattleRoyaleSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader.getTreeModuleHeader

- Kind: function
- Signature: (vModule)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vModule"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader.getTreeModuleIcon

- Kind: function
- Signature: (vModule)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vModule"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader.getTreeModuleSettings

- Kind: function
- Signature: (vModule)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vModule"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader.getTreeVehicleParams

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader.getVehicleProperties

- Kind: function
- Signature: (nationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.battle_royale_settings_loader.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.doc_loaders.battle_royale_settings_loader.reloadBattleRoyaleSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.child (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.childName (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.cleanName (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.copy (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.copyToZip (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.createSection (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.createSectionFromString (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.deleteSection (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.getFirstIndex (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.has_key (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.insertSection (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.isNameClean (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.items (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.keys (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.parentSection (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readBlob (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readBool (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readFloat (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readFloats (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readInt (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readInt64 (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readInts (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readMatrix (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readString (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readStrings (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector2 (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector2s (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector3 (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector3s (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector4 (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector4s (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readWideString (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.readWideStrings (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.rootSection (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.save (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.values (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.write (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeBlob (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeBool (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeFloat (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeFloats (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeInt (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeInt64 (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeInts (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeMatrix (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeString (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeStrings (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector2 (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector2s (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector3 (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector3s (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector4 (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeWideString (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writeWideStrings (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.DataSection.writewriteVector4sBlob (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.DataSection.asBinary (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.DataSection.asBlob (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.DataSection.asBool (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.DataSection.asFloat (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.DataSection.asInt (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.DataSection.asInt64 (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.DataSection.asMatrix (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.DataSection.asString (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.DataSection.asVector2 (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.DataSection.asVector3 (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.DataSection.asVector4 (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.DataSection.asWideString (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.DataSection.isAttribute (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.DataSection.name (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.DataSection.references (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.ModuleData._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.ModuleData._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.ModuleData._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.ModuleData.constParams (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.ModuleData.deltaParams (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.ModuleData.icon (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.ModuleData.params (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.ModuleData.priorityParams (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.ModuleData.titleText (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader.ParamTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.VehicleProperties._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.VehicleProperties._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader.VehicleProperties._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.damage (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.difficulty (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.mobility (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.spotting (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.survivability (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader._AirdropSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._AirdropSettings._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._AirdropSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._AirdropSettings._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._AirdropSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._AirdropSettings._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._AirdropSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._AirdropSettings.marker (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._AirdropSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._BRSettings._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._BRSettings._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._BRSettings._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._BRSettings.detector (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._BRSettings.observerBotMarkersVisibilityDistance (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._BRSettings.radar (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._BRSettings.sounds (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._BRSettings.spawn (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._BRSettings.techTree (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._BRSettings.upgradeAttentionTime (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._BRSettings.vehicleProperties (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings.fadeIn (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings.fadeOut (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings.lifeTime (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader._PriorityParameter — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._PriorityParameter._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._PriorityParameter — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._PriorityParameter._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._PriorityParameter — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._PriorityParameter._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._PriorityParameter — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._PriorityParameter.name (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._PriorityParameter — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._PriorityParameter.type (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._PriorityParameter — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader._RadarSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._RadarSettings._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._RadarSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._RadarSettings._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._RadarSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._RadarSettings._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._RadarSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._RadarSettings.marker (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._RadarSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader._SoundsSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._SoundsSettings._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._SoundsSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._SoundsSettings._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._SoundsSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._SoundsSettings._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._SoundsSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._SoundsSettings.finalEnemiesCount (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._SoundsSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._SoundsSettings.middleAverageLevel (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._SoundsSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader._SpawnSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._SpawnSettings._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._SpawnSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._SpawnSettings._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._SpawnSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._SpawnSettings._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._SpawnSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._SpawnSettings.selectEndingSoonTime (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._SpawnSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings — DECLARES_METHOD → gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings.modules (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings — DECLARES_PROPERTY → gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings.vehicleParams (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.doc_loaders.battle_royale_settings_loader — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.doc_loaders.battle_royale_settings_loader — IMPORTS → logging (Runtime module namespace reference)
- gui.doc_loaders.battle_royale_settings_loader — IMPORTS → resource_helper (Runtime module namespace reference)
- gui.doc_loaders.battle_royale_settings_loader — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:58Z | runtime_introspection | Read-only REPL inventory: 165 symbols and 148 relationships.
