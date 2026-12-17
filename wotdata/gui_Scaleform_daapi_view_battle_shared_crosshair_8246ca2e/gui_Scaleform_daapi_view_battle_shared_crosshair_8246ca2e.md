# gui.Scaleform.daapi.view.battle.shared.crosshair runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.crosshair
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:47Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.crosshair

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CrosshairPanelContainer", 
    "absolute_import", 
    "container", 
    "gm_components", 
    "gm_factory", 
    "plugins", 
    "settings"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "EXTERNAL_FLASH_SETTINGS", 
    "_CrosshairPanelContainer__clearGunMarkers", 
    "_CrosshairPanelContainer__configure", 
    "_CrosshairPanelContainer__exceptionalFadeIn", 
    "_CrosshairPanelContainer__handleRoleHintToggled", 
    "_CrosshairPanelContainer__setGunMarkers", 
    "_CrosshairPanelContainer__toggleFade", 
    "_addPlugins", 
    "_dispose", 
    "_getPlugins", 
    "_populate", 
    "_setSharedLayout", 
    "as_playSound", 
    "clearDistance", 
    "clearMutableDamage", 
    "createExternalComponent", 
    "createGunMarkers", 
    "getDistance", 
    "getPlugins", 
    "getScale", 
    "getViewID", 
    "getZoom", 
    "guiLoader", 
    "invalidateGunMarkers", 
    "sessionProvider", 
    "setDistance", 
    "setGunMarkerColor", 
    "setHasAmmo", 
    "setMutableDamage", 
    "setPosition", 
    "setScale", 
    "setSettings", 
    "setSize", 
    "setViewID", 
    "setZoom", 
    "startPlugins", 
    "stopPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent", 
    "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._CrosshairPanelContainer__clearGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._CrosshairPanelContainer__configure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._CrosshairPanelContainer__exceptionalFadeIn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._CrosshairPanelContainer__handleRoleHintToggled

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._CrosshairPanelContainer__setGunMarkers

- Kind: method
- Signature: (self, gunMarkers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunMarkers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._CrosshairPanelContainer__toggleFade

- Kind: method
- Signature: (self, isFaded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFaded"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._addPlugins

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._getPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._setSharedLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.as_playSound

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.clearDistance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "immediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.clearMutableDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "immediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.createExternalComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.createGunMarkers

- Kind: method
- Signature: (self, markersInfo, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markersInfo", 
      "vehicleInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.getDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.getPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.getScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.getViewID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.getZoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.invalidateGunMarkers

- Kind: method
- Signature: (self, markersInfo, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markersInfo", 
      "vehicleInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setDistance

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "distance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setGunMarkerColor

- Kind: method
- Signature: (self, markerType, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerType", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setHasAmmo

- Kind: method
- Signature: (self, hasAmmo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasAmmo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setMutableDamage

- Kind: method
- Signature: (self, damage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "damage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setPosition

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setScale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setSettings

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setViewID

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setZoom

- Kind: method
- Signature: (self, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoomFactor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.startPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.stopPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 287, 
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

- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._CrosshairPanelContainer__clearGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._CrosshairPanelContainer__configure (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._CrosshairPanelContainer__exceptionalFadeIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._CrosshairPanelContainer__handleRoleHintToggled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._CrosshairPanelContainer__setGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._CrosshairPanelContainer__toggleFade (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._addPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._getPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer._setSharedLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.as_playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.clearDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.clearMutableDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.createExternalComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.createGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.getDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.getPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.getScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.getViewID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.getZoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.invalidateGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setGunMarkerColor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setHasAmmo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setMutableDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setViewID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.setZoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.startPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer.stopPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — INHERITS → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.CrosshairPanelContainer — INHERITS → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair — IMPORTS → gui.Scaleform.daapi.view.battle.shared.crosshair.container (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair — IMPORTS → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_components (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair — IMPORTS → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair — IMPORTS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair — IMPORTS → gui.Scaleform.daapi.view.battle.shared.crosshair.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:47Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 41 relationships.
