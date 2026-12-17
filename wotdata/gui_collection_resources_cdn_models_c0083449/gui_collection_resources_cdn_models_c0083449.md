# gui.collection.resources.cdn.models runtime API

- Module: gui.collection.resources.cdn.models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:53Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.collection.resources.cdn.models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CdnCacheParamsModel", 
    "ConfigModel", 
    "Enum", 
    "Group", 
    "ImageModel", 
    "Model", 
    "Sub", 
    "generateKey", 
    "makeImageID", 
    "normalizeGfImagePath", 
    "typing", 
    "unique"
  ]
}

### gui.collection.resources.cdn.models.CdnCacheParamsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "configUrl", 
    "isReady", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.collection.resources.cdn.models.CdnCacheParamsModel.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.models.CdnCacheParamsModel"
}

### gui.collection.resources.cdn.models.CdnCacheParamsModel.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.models.CdnCacheParamsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/models.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.models.ConfigModel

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

### gui.collection.resources.cdn.models.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.collection.resources.cdn.models.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.models.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.models.Group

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

### gui.collection.resources.cdn.models.ImageModel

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

### gui.collection.resources.cdn.models.ImageModel.getGFPath

- Kind: method
- Signature: (self, fileCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.models.ImageModel", 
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

### gui.collection.resources.cdn.models.ImageModel.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.models.ImageModel"
}

### gui.collection.resources.cdn.models.ImageModel.isDownloaded

- Kind: method
- Signature: (self, fileCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.models.ImageModel", 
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

### gui.collection.resources.cdn.models.Model

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_reprArgs", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.collection.resources.cdn.models.Model._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.models.Model", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/models.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.models.Model.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.models.Model", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/models.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.models.Sub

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

### gui.collection.resources.cdn.models.generateKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "url", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.models.makeImageID

- Kind: function
- Signature: (group, sub, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "group", 
      "sub", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/models.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.models.normalizeGfImagePath

- Kind: function
- Signature: (imgPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "imgPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/utils/path.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.models.unique

- Kind: function
- Signature: (enumeration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enumeration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 825, 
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

- gui.collection.resources.cdn.models.CdnCacheParamsModel — DECLARES_METHOD → gui.collection.resources.cdn.models.CdnCacheParamsModel.reset (Runtime class dictionary)
- gui.collection.resources.cdn.models.CdnCacheParamsModel — DECLARES_PROPERTY → gui.collection.resources.cdn.models.CdnCacheParamsModel.isReady (Runtime property descriptor)
- gui.collection.resources.cdn.models.CdnCacheParamsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.resources.cdn.models.ConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.collection.resources.cdn.models.Enum — DECLARES_METHOD → gui.collection.resources.cdn.models.Enum._convert (Runtime class dictionary)
- gui.collection.resources.cdn.models.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.resources.cdn.models.Group — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.collection.resources.cdn.models.Group — INHERITS → enum.Enum (Runtime class __bases__)
- gui.collection.resources.cdn.models.ImageModel — DECLARES_METHOD → gui.collection.resources.cdn.models.ImageModel.getGFPath (Runtime class dictionary)
- gui.collection.resources.cdn.models.ImageModel — DECLARES_METHOD → gui.collection.resources.cdn.models.ImageModel.isDownloaded (Runtime class dictionary)
- gui.collection.resources.cdn.models.ImageModel — DECLARES_PROPERTY → gui.collection.resources.cdn.models.ImageModel.id (Runtime property descriptor)
- gui.collection.resources.cdn.models.ImageModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.collection.resources.cdn.models.Model — DECLARES_METHOD → gui.collection.resources.cdn.models.Model._reprArgs (Runtime class dictionary)
- gui.collection.resources.cdn.models.Model — DECLARES_METHOD → gui.collection.resources.cdn.models.Model.toDict (Runtime class dictionary)
- gui.collection.resources.cdn.models.Model — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.resources.cdn.models.Sub — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.collection.resources.cdn.models.Sub — INHERITS → enum.Enum (Runtime class __bases__)
- gui.collection.resources.cdn.models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:53Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 18 relationships.
