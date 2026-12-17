# gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:48Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "CROSSHAIR_VIEW_ID", 
    "DefaultGunMarkerComponent", 
    "GUI", 
    "GunMarkerComponent", 
    "GunMarkersComponents", 
    "IGunMarkerComponent", 
    "InputKeyMode", 
    "SPGGunMarkerComponent", 
    "SoftException", 
    "VideoGunMarkerComponent", 
    "_ViewSettings", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "namedtuple", 
    "settings", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.CROSSHAIR_VIEW_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.DefaultGunMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.DefaultGunMarkerComponent._createView

- Kind: method
- Signature: (self, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.DefaultGunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_clearDataProvider", 
    "_createView", 
    "_setupDataProvider", 
    "addView", 
    "destroy", 
    "getMarkerType", 
    "getName", 
    "getScale", 
    "getViewID", 
    "getViewSettings", 
    "isActive", 
    "removeView", 
    "setActive", 
    "setDataProvider", 
    "setScale"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent._clearDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent._createView

- Kind: method
- Signature: (self, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent._setupDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.addView

- Kind: method
- Signature: (self, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.getMarkerType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.getScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.getViewID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.getViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.removeView

- Kind: method
- Signature: (self, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.setActive

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.setDataProvider

- Kind: method
- Signature: (self, markerType, dataProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerType", 
      "dataProvider"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.setScale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addView", 
    "clear", 
    "getComponentByName", 
    "getComponentByType", 
    "getComponentsNumber", 
    "getViewSettings", 
    "popComponent", 
    "removeView", 
    "setScale", 
    "switch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.addView

- Kind: method
- Signature: (self, container, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "container", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.getComponentByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.getComponentByType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerType", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.getComponentsNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.getViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.popComponent

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.removeView

- Kind: method
- Signature: (self, container, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "container", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.setScale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.switch

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "addView", 
    "destroy", 
    "getMarkerType", 
    "getName", 
    "getScale", 
    "getViewID", 
    "getViewSettings", 
    "isActive", 
    "removeView", 
    "setActive", 
    "setDataProvider", 
    "setScale"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.addView

- Kind: method
- Signature: (self, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.getMarkerType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.getScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.getViewID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.getViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.removeView

- Kind: method
- Signature: (self, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.setActive

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.setDataProvider

- Kind: method
- Signature: (self, markerType, dataProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerType", 
      "dataProvider"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.setScale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.InputKeyMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT", 
    "IGNORE_RESULT", 
    "NO_HANDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.SPGGunMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createView", 
    "setScale"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.SPGGunMarkerComponent._createView

- Kind: method
- Signature: (self, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.SPGGunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.SPGGunMarkerComponent.setScale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.SPGGunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.VideoGunMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getViewSettings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.DefaultGunMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.VideoGunMarkerComponent.getViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.VideoGunMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/gm_components.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ViewSettings(viewID, linkage, name, hasView)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "hasView", 
    "linkage", 
    "name", 
    "viewID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ViewSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ViewSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings.hasView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings.linkage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings.viewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._logger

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

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.namedtuple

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

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.viewitems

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

### gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.viewvalues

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

- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.CROSSHAIR_VIEW_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.DefaultGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.DefaultGunMarkerComponent._createView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.DefaultGunMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent._clearDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent._createView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent._setupDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.addView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.getScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.getViewID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.getViewSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.removeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.setDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.addView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.getComponentByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.getComponentByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.getComponentsNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.getViewSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.popComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.removeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents.switch (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkersComponents — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.addView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.getScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.getViewID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.getViewSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.removeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.setDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.IGunMarkerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.InputKeyMode — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.SPGGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.SPGGunMarkerComponent._createView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.SPGGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.SPGGunMarkerComponent.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.SPGGunMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.GunMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.VideoGunMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.VideoGunMarkerComponent.getViewSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.VideoGunMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components.DefaultGunMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings.hasView (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings.linkage (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings.viewID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components._ViewSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components — IMPORTS → GUI (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components — IMPORTS → gui.Scaleform.daapi.view.battle.shared.crosshair.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:48Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 62 relationships.
