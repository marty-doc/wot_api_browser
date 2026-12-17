# frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl runtime API

- Module: frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:02Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DefaultAppearanceCacheController", 
    "FLAppearanceCacheController", 
    "absolute_import"
  ]
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_DefaultAppearanceCacheController__cacheVehicle", 
    "_addListeners", 
    "_appearanceCache", 
    "_cacheAllVehicles", 
    "_cachePlayerGroupVehicles", 
    "_onPlayerGroupsUpdated", 
    "_precache", 
    "_removeListeners", 
    "_setCacheAppearanceFunc", 
    "addVehicleInfo", 
    "arenaLoadCompleted", 
    "getAppearance", 
    "getControllerID", 
    "invalidateVehiclesInfo", 
    "reloadAppearance", 
    "startControl", 
    "stopControl", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IAppearanceCacheController"
  ]
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController._DefaultAppearanceCacheController__cacheVehicle

- Kind: method
- Signature: (self, vId, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController._cacheAllVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclesInfo", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController._cachePlayerGroupVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclesInfo", 
      "groupIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController._onPlayerGroupsUpdated

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController._precache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclesInfo", 
      "groupIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController._setCacheAppearanceFunc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo", 
      "callback", 
      "strCD", 
      "needLoad"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.reloadAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo", 
      "callback", 
      "strCD", 
      "oldStrCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.FLAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController._DefaultAppearanceCacheController__cacheVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController._addListeners (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController._cacheAllVehicles (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController._cachePlayerGroupVehicles (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController._onPlayerGroupsUpdated (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController._precache (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController._removeListeners (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController._setCacheAppearanceFunc (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.addVehicleInfo (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.arenaLoadCompleted (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.getAppearance (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.getControllerID (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.invalidateVehiclesInfo (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.reloadAppearance (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.startControl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.stopControl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController.updateVehiclesInfo (Runtime class dictionary)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.DefaultAppearanceCacheController — INHERITS → gui.battle_control.arena_info.interfaces.IAppearanceCacheController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.appearance_cache_ctrls.frontline_appearance_cache_ctrl.FLAppearanceCacheController — INHERITS → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:02Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 19 relationships.
