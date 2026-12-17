# gui.Scaleform.daapi.view.meta.StorageViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.StorageViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:13Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.StorageViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "StorageViewMeta", 
    "View"
  ]
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_selectSectionS", 
    "as_setButtonCounterS", 
    "as_setDataS", 
    "navigateToHangar", 
    "onClose"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta.as_selectSectionS

- Kind: method
- Signature: (self, sectionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectionIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StorageViewMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta.as_setButtonCounterS

- Kind: method
- Signature: (self, sectionIdx, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sectionIdx", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StorageViewMeta.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StorageViewMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta.navigateToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StorageViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StorageViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__tutorialLoader", 
    "_destroy", 
    "_populate", 
    "alias", 
    "canBeClosed", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "initSoundManager", 
    "isViewModal", 
    "isVisible", 
    "key", 
    "layer", 
    "onFocusIn", 
    "setCurrentScope", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "setupContextHints", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "viewScope"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta", 
    "gui.Scaleform.framework.entities.view_interface.ViewInterface"
  ]
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View"
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.getUniqueName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.initSoundManager

- Kind: method
- Signature: (self, soundSpace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundSpace"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View"
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View"
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.setCurrentScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.setParentWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View"
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.setupContextHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hintID", 
      "hintsArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View"
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View"
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View"
}

### gui.Scaleform.daapi.view.meta.StorageViewMeta.View.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageViewMeta.View"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta.as_selectSectionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta.as_setButtonCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta.navigateToHangar (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.StorageViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.View._destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.View._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.canBeClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.getParentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.getUniqueName (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.initSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.isViewModal (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.setCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.setParentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.setUniqueName (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.setupContextHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.key (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.layer (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.soundManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.uniqueName (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.StorageViewMeta.View.viewScope (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.StorageViewMeta.View — INHERITS → gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:13Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 32 relationships.
