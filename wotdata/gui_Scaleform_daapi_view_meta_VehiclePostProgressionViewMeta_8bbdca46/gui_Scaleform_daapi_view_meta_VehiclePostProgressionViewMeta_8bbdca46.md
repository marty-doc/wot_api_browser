# gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:37Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "VehiclePostProgressionBaseView", 
    "VehiclePostProgressionViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_PROGRESSION_INJECT_ALIAS", 
    "_VehiclePostProgressionBaseView__createDiffVehicle", 
    "_VehiclePostProgressionBaseView__itemsCache", 
    "_VehiclePostProgressionBaseView__onCustomProgressionState", 
    "_VehiclePostProgressionBaseView__onViewRendered", 
    "_VehiclePostProgressionBaseView__updateCustomVehicle", 
    "_addListeners", 
    "_checkNationChange", 
    "_checkPostProgressionExists", 
    "_dispose", 
    "_getDiffVehicle", 
    "_getModVehicle", 
    "_getVehicle", 
    "_onExit", 
    "_onRegisterFlashComponent", 
    "_onSyncCompleted", 
    "_populate", 
    "_removeListeners", 
    "_updateData", 
    "_updateTitle", 
    "_updateVehicle", 
    "onClose", 
    "registerFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewBaseMeta.VehiclePostProgressionViewBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__createDiffVehicle

- Kind: method
- Signature: (self, prevState, customState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "customState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__onCustomProgressionState

- Kind: method
- Signature: (self, state, needDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "needDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__onViewRendered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__updateCustomVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "isMerge", 
      "needDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._checkNationChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._checkPostProgressionExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._getDiffVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._getModVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._onExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._onSyncCompleted

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._updateData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._updateTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._updateVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "alias"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "compareVehicle", 
    "goToVehicleView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView"
  ]
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionViewMeta.compareVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehiclePostProgressionViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionViewMeta.goToVehicleView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehiclePostProgressionViewMeta.py", 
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

- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__createDiffVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__onCustomProgressionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__onViewRendered (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__updateCustomVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._checkNationChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._checkPostProgressionExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._getDiffVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._getModVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._onExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._onSyncCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._updateTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView._updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionBaseView — INHERITS → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewBaseMeta.VehiclePostProgressionViewBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionViewMeta.compareVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionViewMeta.goToVehicleView (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:37Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.
