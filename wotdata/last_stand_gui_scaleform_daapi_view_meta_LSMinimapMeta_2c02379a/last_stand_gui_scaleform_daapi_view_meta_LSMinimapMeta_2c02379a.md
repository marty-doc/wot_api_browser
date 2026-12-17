# last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta runtime API

- Module: last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:29Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ClassicMinimapComponent", 
    "LSMinimapMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_setupPlugins", 
    "getMinimapDimensions", 
    "hasMinimapGrid"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent.getMinimapDimensions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent.hasMinimapGrid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setMapDimensionsS", 
    "as_setZoomModeS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta.as_setMapDimensionsS

- Kind: method
- Signature: (self, widthPx, heightPx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "widthPx", 
      "heightPx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSMinimapMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta.as_setZoomModeS

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSMinimapMeta.py", 
    "first_line": 11, 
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

- last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent._setupPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent.getMinimapDimensions (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent.hasMinimapGrid (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta.as_setMapDimensionsS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta.as_setZoomModeS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta — INHERITS → gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:29Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
