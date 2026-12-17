# gui.shared.image_helper runtime API

- Module: gui.shared.image_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:09Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.shared.image_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "attribute_count": 5, 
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
  "attribute_count": 3, 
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
  "owner_class": "gui.shared.image_helper.ImageHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "image", 
      "temp"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/image_helper.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.image_helper.ImageHelper.removeTextureFromMemory

- Kind: method
- Signature: (textureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.image_helper.ImageHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "textureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/image_helper.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.image_helper.ImageHelper.requestImageByUrl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.image_helper.ImageHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "url", 
      "callback", 
      "size", 
      "defaultGetter"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/image_helper.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.image_helper.ImagesFetchCoordinator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.shared.image_helper.ImagesFetchCoordinator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/image_helper.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.image_helper.ImagesFetchCoordinator.clearMappedImageByUrl

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.image_helper.ImagesFetchCoordinator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/image_helper.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.image_helper.ImagesFetchCoordinator.fetchImageByUrl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.image_helper.ImagesFetchCoordinator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.image_helper.ImagesFetchCoordinator.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.image_helper.ImagesFetchCoordinator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/image_helper.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.image_helper.LOG_ERROR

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

### gui.shared.image_helper.LOG_WARNING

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
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.image_helper.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.image_helper.getImageSize

- Kind: function
- Signature: (imageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "imageData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.image_helper.getTextureLinkByID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "imageID", 
      "prefix"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "img://"
    ], 
    "filename": "scripts/client/gui/shared/image_helper.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.image_helper.mapTextureToTheMemory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "textureData", 
      "uniqueID", 
      "temp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.image_helper.readLocalImage

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/image_helper.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.image_helper.removeTextureFromMemory

- Kind: function
- Signature: (textureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "textureID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.image_helper.viewitems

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

### gui.shared.image_helper.viewvalues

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

- 2026-12-17T12:46:09Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 12 relationships.
