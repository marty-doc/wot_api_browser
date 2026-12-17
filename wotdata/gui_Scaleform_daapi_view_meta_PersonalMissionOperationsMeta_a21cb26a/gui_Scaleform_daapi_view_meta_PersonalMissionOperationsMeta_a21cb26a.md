# gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:39:08Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "PersonalMissionOperationsMeta", 
    "View"
  ]
}

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setOperationsS", 
    "as_setTitleS", 
    "closeView", 
    "onOperationClick", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta.as_setOperationsS

- Kind: method
- Signature: (self, operations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operations"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionOperationsMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta.as_setTitleS

- Kind: method
- Signature: (self, titleVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "titleVO"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionOperationsMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionOperationsMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta.onOperationClick

- Kind: method
- Signature: (self, pmType, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pmType", 
      "operationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionOperationsMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta.showInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionOperationsMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View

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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View", 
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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View", 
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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View"
}

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View", 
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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View", 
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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View", 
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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View", 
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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.getUniqueName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View", 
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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.initSoundManager

- Kind: method
- Signature: (self, soundSpace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View", 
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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View", 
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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View", 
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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View"
}

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View"
}

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View", 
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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.setCurrentScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View", 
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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.setParentWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View", 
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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View", 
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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View", 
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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View"
}

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.setupContextHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View", 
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

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View"
}

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View"
}

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View"
}

### gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta.as_setOperationsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta.as_setTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta.onOperationClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.PersonalMissionOperationsMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View._destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.canBeClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.getParentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.getUniqueName (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.initSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.isViewModal (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.setCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.setParentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.setUniqueName (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.setupContextHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.key (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.layer (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.soundManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.uniqueName (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View.viewScope (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.PersonalMissionOperationsMeta.View — INHERITS → gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:39:08Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 32 relationships.
