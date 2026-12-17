# gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:49Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LobbyVehicleMarkerViewMeta", 
    "View"
  ]
}

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_createCustomMarkerS", 
    "as_createMarkerS", 
    "as_createPlatoonMarkerS", 
    "as_removeMarkerS", 
    "onMarkerClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta.as_createCustomMarkerS

- Kind: method
- Signature: (self, id, icon, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "id", 
      "icon", 
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LobbyVehicleMarkerViewMeta.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta.as_createMarkerS

- Kind: method
- Signature: (self, id, vType, vName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "id", 
      "vType", 
      "vName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LobbyVehicleMarkerViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta.as_createPlatoonMarkerS

- Kind: method
- Signature: (self, id, vType, pName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "id", 
      "vType", 
      "pName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LobbyVehicleMarkerViewMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta.as_removeMarkerS

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LobbyVehicleMarkerViewMeta.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta.onMarkerClick

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LobbyVehicleMarkerViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View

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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View", 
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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View", 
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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View"
}

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View", 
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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View", 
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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View", 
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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View", 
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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.getUniqueName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View", 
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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.initSoundManager

- Kind: method
- Signature: (self, soundSpace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View", 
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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View", 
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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View", 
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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View"
}

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View"
}

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View", 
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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.setCurrentScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View", 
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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.setParentWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View", 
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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View", 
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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View", 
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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View"
}

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.setupContextHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View", 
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

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View"
}

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View"
}

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View"
}

### gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta.as_createCustomMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta.as_createMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta.as_createPlatoonMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta.as_removeMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta.onMarkerClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View._destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.canBeClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.getParentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.getUniqueName (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.initSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.isViewModal (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.setCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.setParentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.setUniqueName (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.setupContextHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.key (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.layer (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.soundManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.uniqueName (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View.viewScope (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.View — INHERITS → gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:49Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 32 relationships.
