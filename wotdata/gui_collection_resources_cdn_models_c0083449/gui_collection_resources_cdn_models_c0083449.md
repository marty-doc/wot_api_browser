# gui.collection.resources.cdn.models runtime API

- Module: gui.collection.resources.cdn.models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:49Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.collection.resources.cdn.models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "attribute_count": 8, 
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
  "owner_class": "gui.collection.resources.cdn.models.CdnCacheParamsModel"
}

### gui.collection.resources.cdn.models.ConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 23, 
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
  "owner_class": "gui.collection.resources.cdn.models.Enum"
}

### gui.collection.resources.cdn.models.Group

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 14, 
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
  "owner_class": "gui.collection.resources.cdn.models.ImageModel"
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
  "owner_class": "gui.collection.resources.cdn.models.ImageModel"
}

### gui.collection.resources.cdn.models.Model

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "gui.collection.resources.cdn.models.Model"
}

### gui.collection.resources.cdn.models.Model.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.models.Model"
}

### gui.collection.resources.cdn.models.Sub

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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
  "callable": true
}

### gui.collection.resources.cdn.models.makeImageID

- Kind: function
- Signature: (group, sub, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.resources.cdn.models.normalizeGfImagePath

- Kind: function
- Signature: (imgPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.resources.cdn.models.unique

- Kind: function
- Signature: (enumeration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T22:45:01Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 18 relationships.
