# gui.collection.resources.cdn.config runtime API

- Module: gui.collection.resources.cdn.config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:52Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.collection.resources.cdn.config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ConfigModel", 
    "Group", 
    "ImageModel", 
    "Sub", 
    "configSchema", 
    "createConfigModel", 
    "fields", 
    "imageSchema", 
    "schemas", 
    "typing", 
    "validate"
  ]
}

### gui.collection.resources.cdn.config.ConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "images"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.collection.resources.cdn.config.Group

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BG", 
    "ITEM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.collection.resources.cdn.config.ImageModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ImageModel__id", 
    "_ImageModel__imageCacheKey", 
    "getGFPath", 
    "group", 
    "id", 
    "isDownloaded", 
    "name", 
    "sub", 
    "url"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.collection.resources.cdn.config.ImageModel.getGFPath

- Kind: method
- Signature: (self, fileCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.config.ImageModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fileCache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/models.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.config.ImageModel.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.config.ImageModel"
}

### gui.collection.resources.cdn.config.ImageModel.isDownloaded

- Kind: method
- Signature: (self, fileCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.config.ImageModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fileCache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/models.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.config.Sub

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BP_10", 
    "BP_11", 
    "BP_12", 
    "ICON", 
    "LARGE", 
    "LARGEST", 
    "MEDIUM", 
    "RECEIVED", 
    "SMALL", 
    "SMALLEST", 
    "UNRECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.collection.resources.cdn.config.createConfigModel

- Kind: function
- Signature: (rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/config.py", 
    "first_line": 37, 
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

- gui.collection.resources.cdn.config.ConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.collection.resources.cdn.config.Group — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.collection.resources.cdn.config.Group — INHERITS → enum.Enum (Runtime class __bases__)
- gui.collection.resources.cdn.config.ImageModel — DECLARES_METHOD → gui.collection.resources.cdn.config.ImageModel.getGFPath (Runtime class dictionary)
- gui.collection.resources.cdn.config.ImageModel — DECLARES_METHOD → gui.collection.resources.cdn.config.ImageModel.isDownloaded (Runtime class dictionary)
- gui.collection.resources.cdn.config.ImageModel — DECLARES_PROPERTY → gui.collection.resources.cdn.config.ImageModel.id (Runtime property descriptor)
- gui.collection.resources.cdn.config.ImageModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.collection.resources.cdn.config.Sub — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.collection.resources.cdn.config.Sub — INHERITS → enum.Enum (Runtime class __bases__)
- gui.collection.resources.cdn.config — IMPORTS → dict2model.fields (Runtime module namespace reference)
- gui.collection.resources.cdn.config — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- gui.collection.resources.cdn.config — IMPORTS → dict2model.validate (Runtime module namespace reference)
- gui.collection.resources.cdn.config — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:52Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 13 relationships.
