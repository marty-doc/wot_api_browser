# gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:36:53Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ClientSelectableRankedObject", 
    "HangarSelectableLogic", 
    "PreviewSelectableLogic", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ClientSelectableRankedObject__onGameModeStatusUpdate", 
    "_ClientSelectableRankedObject__rankedController", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject._ClientSelectableRankedObject__onGameModeStatusUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableRankedObject.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableRankedObject.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableRankedObject.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableRankedObject.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_HangarSelectableLogic__fade3DEntity", 
    "_HangarSelectableLogic__hangarSpace", 
    "_HangarSelectableLogic__highlight3DEntity", 
    "_HangarSelectableLogic__onMouseEnter", 
    "_filterEntity", 
    "_onMouseDown", 
    "_onMouseEnter", 
    "_onMouseExit", 
    "_onMouseUp", 
    "_onNotifyCursorOver3dScene", 
    "fini", 
    "init"
  ], 
  "bases": [
    "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._filterEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._onMouseEnter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._onMouseExit

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._onNotifyCursorOver3dScene

- Kind: method
- Signature: (self, isCursorOver3dScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCursorOver3dScene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.PreviewSelectableLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_filterEntity"
  ], 
  "bases": [
    "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.PreviewSelectableLogic._filterEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.PreviewSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/preview_selectable_logic.py", 
    "first_line": 9, 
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

- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject._ClientSelectableRankedObject__onGameModeStatusUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject.onEnterWorld (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject.onLeaveWorld (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject.onMouseClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.ClientSelectableRankedObject — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._filterEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._onMouseDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._onMouseEnter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._onMouseExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._onMouseUp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.HangarSelectableLogic — INHERITS → hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.PreviewSelectableLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.PreviewSelectableLogic._filterEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_selectable_logic.PreviewSelectableLogic — INHERITS → hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:36:53Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 19 relationships.
