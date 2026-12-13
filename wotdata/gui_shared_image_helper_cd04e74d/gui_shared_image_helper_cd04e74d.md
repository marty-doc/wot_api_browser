# gui.shared.image_helper runtime API

- Module: gui.shared.image_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:22Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.shared.image_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "GF_RES_PROTOCOL", 
    "ImageHelper", 
    "ImagesFetchCoordinator", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "ResMgr", 
    "absolute_import", 
    "adisp_async", 
    "getImageSize", 
    "getTextureLinkByID", 
    "mapTextureToTheMemory", 
    "readLocalImage", 
    "removeTextureFromMemory", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.shared.image_helper.GF_RES_PROTOCOL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CACHED_IMG", 
    "CAMO", 
    "IMG", 
    "PNUM", 
    "SWF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.image_helper.ImageHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getMemoryTexturePath", 
    "removeTextureFromMemory", 
    "requestImageByUrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.image_helper.ImageHelper.getMemoryTexturePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.image_helper.ImageHelper"
}

### gui.shared.image_helper.ImageHelper.removeTextureFromMemory

- Kind: method
- Signature: (textureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.image_helper.ImageHelper"
}

### gui.shared.image_helper.ImageHelper.requestImageByUrl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.image_helper.ImageHelper"
}

### gui.shared.image_helper.ImagesFetchCoordinator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clearAllMappedImages", 
    "clearMappedImageByUrl", 
    "fetchImageByUrl", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.image_helper.ImagesFetchCoordinator.clearAllMappedImages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.image_helper.ImagesFetchCoordinator"
}

### gui.shared.image_helper.ImagesFetchCoordinator.clearMappedImageByUrl

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.image_helper.ImagesFetchCoordinator"
}

### gui.shared.image_helper.ImagesFetchCoordinator.fetchImageByUrl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.image_helper.ImagesFetchCoordinator"
}

### gui.shared.image_helper.ImagesFetchCoordinator.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.image_helper.ImagesFetchCoordinator"
}

### gui.shared.image_helper.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.image_helper.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.image_helper.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.image_helper.getImageSize

- Kind: function
- Signature: (imageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.image_helper.getTextureLinkByID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.image_helper.mapTextureToTheMemory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.image_helper.readLocalImage

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.image_helper.removeTextureFromMemory

- Kind: function
- Signature: (textureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.image_helper.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.image_helper.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.shared.image_helper.GF_RES_PROTOCOL — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.image_helper.ImageHelper — DECLARES_METHOD → gui.shared.image_helper.ImageHelper.getMemoryTexturePath (Runtime class dictionary)
- gui.shared.image_helper.ImageHelper — DECLARES_METHOD → gui.shared.image_helper.ImageHelper.removeTextureFromMemory (Runtime class dictionary)
- gui.shared.image_helper.ImageHelper — DECLARES_METHOD → gui.shared.image_helper.ImageHelper.requestImageByUrl (Runtime class dictionary)
- gui.shared.image_helper.ImageHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.image_helper.ImagesFetchCoordinator — DECLARES_METHOD → gui.shared.image_helper.ImagesFetchCoordinator.clearAllMappedImages (Runtime class dictionary)
- gui.shared.image_helper.ImagesFetchCoordinator — DECLARES_METHOD → gui.shared.image_helper.ImagesFetchCoordinator.clearMappedImageByUrl (Runtime class dictionary)
- gui.shared.image_helper.ImagesFetchCoordinator — DECLARES_METHOD → gui.shared.image_helper.ImagesFetchCoordinator.fetchImageByUrl (Runtime class dictionary)
- gui.shared.image_helper.ImagesFetchCoordinator — DECLARES_METHOD → gui.shared.image_helper.ImagesFetchCoordinator.fini (Runtime class dictionary)
- gui.shared.image_helper.ImagesFetchCoordinator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.image_helper — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.image_helper — IMPORTS → ResMgr (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:22Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 12 relationships.
