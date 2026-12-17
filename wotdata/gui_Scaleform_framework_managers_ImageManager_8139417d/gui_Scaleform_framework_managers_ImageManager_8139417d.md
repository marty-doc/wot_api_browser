# gui.Scaleform.framework.managers.ImageManager runtime API

- Module: gui.Scaleform.framework.managers.ImageManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:30Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.managers.ImageManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "ImageManager", 
    "ImageManagerMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.framework.managers.ImageManager.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.framework.managers.ImageManager.ImageManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_dispose", 
    "_populate", 
    "loadImages", 
    "unloadImages"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ImageManagerMeta.ImageManagerMeta"
  ]
}

### gui.Scaleform.framework.managers.ImageManager.ImageManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ImageManager.ImageManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/ImageManager.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.ImageManager.ImageManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ImageManager.ImageManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/ImageManager.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.ImageManager.ImageManager.loadImages

- Kind: method
- Signature: (self, sourceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ImageManager.ImageManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sourceData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/ImageManager.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.ImageManager.ImageManager.unloadImages

- Kind: method
- Signature: (self, sourceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ImageManager.ImageManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sourceData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/ImageManager.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_loadImagesS", 
    "as_setImageCacheSettingsS", 
    "as_unloadImagesS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta.as_loadImagesS

- Kind: method
- Signature: (self, sourceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sourceData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ImageManagerMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta.as_setImageCacheSettingsS

- Kind: method
- Signature: (self, maxSize, minSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "maxSize", 
      "minSize"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ImageManagerMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta.as_unloadImagesS

- Kind: method
- Signature: (self, sourceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sourceData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ImageManagerMeta.py", 
    "first_line": 24, 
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

- gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta.as_loadImagesS (Runtime class dictionary)
- gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta.as_setImageCacheSettingsS (Runtime class dictionary)
- gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta.as_unloadImagesS (Runtime class dictionary)
- gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.managers.ImageManager.ImageManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ImageManager.ImageManager._dispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.ImageManager.ImageManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ImageManager.ImageManager._populate (Runtime class dictionary)
- gui.Scaleform.framework.managers.ImageManager.ImageManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ImageManager.ImageManager.loadImages (Runtime class dictionary)
- gui.Scaleform.framework.managers.ImageManager.ImageManager — DECLARES_METHOD → gui.Scaleform.framework.managers.ImageManager.ImageManager.unloadImages (Runtime class dictionary)
- gui.Scaleform.framework.managers.ImageManager.ImageManager — INHERITS → gui.Scaleform.framework.entities.abstract.ImageManagerMeta.ImageManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.managers.ImageManager — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:30Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
