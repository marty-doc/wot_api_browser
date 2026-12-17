# frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta runtime API

- Module: frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:01Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FrontlineMinimapMeta", 
    "MinimapComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setMapDimensionsS", 
    "as_setMapShortcutKeyCodeS", 
    "as_setZoomModeS", 
    "as_updateSectorStateStatsS", 
    "onZoomModeChanged"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.as_setMapDimensionsS

- Kind: method
- Signature: (self, widthPx, heightPx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "widthPx", 
      "heightPx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineMinimapMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.as_setMapShortcutKeyCodeS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineMinimapMeta.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.as_setZoomModeS

- Kind: method
- Signature: (self, mode, modeText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "modeText"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineMinimapMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.as_updateSectorStateStatsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineMinimapMeta.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.onZoomModeChanged

- Kind: method
- Signature: (self, change)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "change"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineMinimapMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_MinimapComponent__createComponent", 
    "_MinimapComponent__destroyComponent", 
    "_MinimapComponent__logEntryError", 
    "_createFlashComponent", 
    "_dispose", 
    "_getFlashName", 
    "_getMinimapSize", 
    "_getMinimapTexture", 
    "_populate", 
    "_processMinimapSize", 
    "_setupPlugins", 
    "addEntry", 
    "applyNewSize", 
    "canChangeAlpha", 
    "delEntry", 
    "getBoundingBox", 
    "getCellIdFromPosition", 
    "getCellName", 
    "getComponent", 
    "getImagePath", 
    "getMinimapDimensions", 
    "getPlugin", 
    "getPlugins", 
    "hasMinimapGrid", 
    "invoke", 
    "isModalViewShown", 
    "move", 
    "onMinimapClicked", 
    "playSound2D", 
    "sessionProvider", 
    "setActive", 
    "setMatrix"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
    "gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._MinimapComponent__createComponent

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._MinimapComponent__destroyComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._MinimapComponent__logEntryError

- Kind: method
- Signature: (self, entryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._createFlashComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._getFlashName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._getMinimapSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._getMinimapTexture

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._processMinimapSize

- Kind: method
- Signature: (self, minSize, maxSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "minSize", 
      "maxSize"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.addEntry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "symbol", 
      "container", 
      "matrix", 
      "active", 
      "transformProps"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.applyNewSize

- Kind: method
- Signature: (self, sizeIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sizeIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.canChangeAlpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.delEntry

- Kind: method
- Signature: (self, entryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getBoundingBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getCellIdFromPosition

- Kind: method
- Signature: (self, position, boundingBox)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "boundingBox"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getCellName

- Kind: method
- Signature: (self, cellId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cellId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getComponent

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getImagePath

- Kind: method
- Signature: (cls, minimapTexture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "minimapTexture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getMinimapDimensions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getPlugin

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.hasMinimapGrid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.invoke

- Kind: method
- Signature: (self, entryID, *signature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entryID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.isModalViewShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.move

- Kind: method
- Signature: (self, entryID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entryID", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.onMinimapClicked

- Kind: method
- Signature: (self, x, y, buttonIdx, mapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "buttonIdx", 
      "mapScaleIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.playSound2D

- Kind: method
- Signature: (self, soundID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.setActive

- Kind: method
- Signature: (self, entryID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entryID", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.setMatrix

- Kind: method
- Signature: (self, entryID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entryID", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.py", 
    "first_line": 95, 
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

- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.as_setMapDimensionsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.as_setMapShortcutKeyCodeS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.as_setZoomModeS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.as_updateSectorStateStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.onZoomModeChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._MinimapComponent__createComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._MinimapComponent__destroyComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._MinimapComponent__logEntryError (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._createFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._getFlashName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._getMinimapSize (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._getMinimapTexture (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._processMinimapSize (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._setupPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.addEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.applyNewSize (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.canChangeAlpha (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.delEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getBoundingBox (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getCellIdFromPosition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getCellName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getImagePath (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getMinimapDimensions (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getPlugin (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.hasMinimapGrid (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.invoke (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.isModalViewShown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.move (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.onMinimapClicked (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.playSound2D (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.setActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.setMatrix (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent — INHERITS → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:01Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 39 relationships.
