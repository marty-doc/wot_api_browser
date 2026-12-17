# gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl runtime API

- Module: gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:00Z
- Symbols: 197
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "DefaultAppearanceCacheController", 
    "EventAppearanceCacheController", 
    "ModelStates", 
    "ModelsSetParams", 
    "Outfit", 
    "VehicleDamageState", 
    "VehicleDescriptor", 
    "_logger", 
    "absolute_import", 
    "camouflages", 
    "getOutfitComponent", 
    "iteritems", 
    "itervalues", 
    "logging", 
    "model_assembler", 
    "uniprof"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController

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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController._DefaultAppearanceCacheController__cacheVehicle

- Kind: method
- Signature: (self, vId, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController._cacheAllVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController._cachePlayerGroupVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController._onPlayerGroupsUpdated

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController._precache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController._setCacheAppearanceFunc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.reloadAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_addListeners", 
    "_removeListeners", 
    "_updateSpawnList", 
    "collectPrerequisitesForEventBattle", 
    "startControl", 
    "stopControl", 
    "updateSpawnList"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController._updateSpawnList

- Kind: method
- Signature: (self, spawnListData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spawnListData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController.collectPrerequisitesForEventBattle

- Kind: method
- Signature: (typeDescriptor, outfit, spaceID, isTurretDetached, damageState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "typeDescriptor", 
      "outfit", 
      "spaceID", 
      "isTurretDetached", 
      "damageState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController.updateSpawnList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DESTROYED", 
    "EXPLODED", 
    "UNDAMAGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ModelsSetParams(skin, state, attachments)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attachments", 
    "skin", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ModelsSetParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ModelsSetParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams.attachments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_Outfit__getTypeRegions", 
    "_Outfit__itemsCounter", 
    "_Outfit__styleProgressionLevel", 
    "_Outfit__styleSerialNumber", 
    "_construct", 
    "_containers", 
    "_id", 
    "_originalCDT", 
    "_styleDescr", 
    "_validateVehicle", 
    "_vehicleCD", 
    "adjust", 
    "chassis", 
    "clear", 
    "containers", 
    "copy", 
    "customizationDisplayType", 
    "diff", 
    "discard", 
    "getContainer", 
    "gun", 
    "has", 
    "hull", 
    "id", 
    "invalidate", 
    "invalidateItemsCounter", 
    "isEmpty", 
    "isEqual", 
    "items", 
    "itemsCounter", 
    "itemsFull", 
    "misc", 
    "modelsSet", 
    "originalCustomizationDisplayType", 
    "pack", 
    "patch", 
    "progressionLevel", 
    "removePreview", 
    "removeStyle", 
    "serialNumber", 
    "setContainer", 
    "setProgressionLevel", 
    "setSerialNumber", 
    "slots", 
    "slotsData", 
    "style", 
    "turret", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.HasStrCD"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit._Outfit__getTypeRegions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleDescriptor", 
      "type", 
      "vehiclePartIds"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit._construct

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit._validateVehicle

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.containers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.customizationDisplayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.getContainer

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.has

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.invalidateItemsCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.isEqual

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.itemsCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.itemsFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.misc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.originalCustomizationDisplayType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.patch

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.progressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.removePreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.removeStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.serialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.setContainer

- Kind: method
- Signature: (self, areaID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "areaID", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.setProgressionLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.setSerialNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.slots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.slotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.style

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.vehicleCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "MODEL_STATE_NAMES", 
    "_VehicleDamageState__healthToStateMap", 
    "_VehicleDamageState__stateToModelEffectsMap", 
    "effect", 
    "getState", 
    "getStateParams", 
    "isAlive", 
    "isCrewActive", 
    "isCrewDeath", 
    "isCurrentModelDamaged", 
    "isCurrentModelExploded", 
    "isCurrentModelUndamaged", 
    "isDamagedModel", 
    "isExplodedModel", 
    "isSubmersionDeath", 
    "isUndamagedModel", 
    "modelState", 
    "state", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.effect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.getState

- Kind: method
- Signature: (health, isCrewActive, isUnderWater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "health", 
      "isCrewActive", 
      "isUnderWater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.getStateParams

- Kind: method
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isCrewActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isCrewDeath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isCurrentModelDamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isCurrentModelExploded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isCurrentModelUndamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isDamagedModel

- Kind: method
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isExplodedModel

- Kind: method
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isSubmersionDeath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isUndamagedModel

- Kind: method
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.update

- Kind: method
- Signature: (self, health, isCrewActive, isUnderWater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "health", 
      "isCrewActive", 
      "isUnderWater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 138, 
  "attribute_names": [
    "_VehicleDescriptor__activeGunShotIdx", 
    "_VehicleDescriptor__activeGunShotPosition", 
    "_VehicleDescriptor__activeTurretPos", 
    "_VehicleDescriptor__applyExternalData", 
    "_VehicleDescriptor__boundingRadius", 
    "_VehicleDescriptor__checkCompatibilityWithOptDevices", 
    "_VehicleDescriptor__computeWeight", 
    "_VehicleDescriptor__getChassisEffectNames", 
    "_VehicleDescriptor__getExtDataValue", 
    "_VehicleDescriptor__getIsHullAimingAvailable", 
    "_VehicleDescriptor__get_boundingRadius", 
    "_VehicleDescriptor__initFromCompactDescr", 
    "_VehicleDescriptor__installGun", 
    "_VehicleDescriptor__recoveryOriginalComponents", 
    "_VehicleDescriptor__selectBestHull", 
    "_VehicleDescriptor__selectTurretForGun", 
    "_VehicleDescriptor__setHullAndCall", 
    "_VehicleDescriptor__set_activeGunShotIndex", 
    "_VehicleDescriptor__set_activeGunShotPosition", 
    "_VehicleDescriptor__set_activeTurretPos", 
    "_VehicleDescriptor__updateAttributes", 
    "_customRoleSlotTypeId", 
    "_defaultMaxHealth", 
    "_maxHealth", 
    "_modifications", 
    "_optDevSlotsMap", 
    "_rebuildOptDevSlotsMap", 
    "_updateSupplySlots", 
    "activeGunShotIndex", 
    "activeGunShotPosition", 
    "activeTurretPosition", 
    "applyDescrModifyAttrs", 
    "applyModificationsAttrs", 
    "applyOptDevFactorsForAspect", 
    "applyOptionalDevicesMiscAttrs", 
    "battleModifiers", 
    "boundingRadius", 
    "camouflages", 
    "chassis", 
    "chassisCfg", 
    "clipReloadExtraName", 
    "computeBaseInvisibility", 
    "customRoleSlotTypeId", 
    "defaultMaxHealth", 
    "descrModifyAttrsApplied", 
    "engine", 
    "enhancements", 
    "extras", 
    "extrasDict", 
    "fuelTank", 
    "getComponentsByType", 
    "getCost", 
    "getDevices", 
    "getHitTesterManagers", 
    "getMaxRepairCost", 
    "getModificationsFilter", 
    "getOptDevSupplySlot", 
    "getPostProgressionDynAttrs", 
    "getPostProgressionModifications", 
    "getShot", 
    "getSlotPrefabs", 
    "gun", 
    "gunInstallations", 
    "gunReloadExtraName", 
    "hasAutoSiegeMode", 
    "hasBurnout", 
    "hasBurst", 
    "hasCharge", 
    "hasDualAccuracy", 
    "hasHydraulicChassis", 
    "hasRocketAcceleration", 
    "hasSiegeMode", 
    "hasSpeedometer", 
    "hasStagedJetBoosters", 
    "hasTag", 
    "hasTurboshaftEngine", 
    "hasWheeledDash", 
    "hull", 
    "installComponent", 
    "installCustomRoleSlot", 
    "installEnhancements", 
    "installModifications", 
    "installOptDevsSequence", 
    "installOptionalDevice", 
    "installTurret", 
    "isAutoShootGunVehicle", 
    "isDualgunVehicle", 
    "isHullAimingAvailable", 
    "isPitchHullAimingAvailable", 
    "isTrackWithinTrack", 
    "isTwinGunVehicle", 
    "isUnlimitedClipVehicle", 
    "isWheeledOnMoveRotation", 
    "isWheeledOnSpotRotation", 
    "isWheeledVehicle", 
    "isYawHullAimingAvailable", 
    "iterOptDevsWithSlots", 
    "keepPrereqs", 
    "level", 
    "makeCompactDescr", 
    "maxHealth", 
    "maxHullAimingPitch", 
    "mayInstallComponent", 
    "mayInstallOptDevsSequence", 
    "mayInstallOptionalDevice", 
    "mayInstallTurret", 
    "maySwapOptionalDevice", 
    "mechanicsParams", 
    "minHullAimingPitch", 
    "miscAttrs", 
    "modifications", 
    "name", 
    "objectSlots", 
    "observerPosOnChassis", 
    "observerPosOnTurret", 
    "onSiegeStateChanged", 
    "optionalDevices", 
    "physics", 
    "playerEmblems", 
    "playerInscriptions", 
    "prerequisites", 
    "radio", 
    "rebuildAttrs", 
    "removeOptionalDevice", 
    "role", 
    "rollingFriction", 
    "setCamouflage", 
    "setPlayerEmblem", 
    "setPlayerInscription", 
    "shootExtraName", 
    "shot", 
    "supplySlots", 
    "swapOptionalDevice", 
    "turret", 
    "turrets", 
    "type", 
    "visibilityCheckPoints", 
    "xphysics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__applyExternalData

- Kind: method
- Signature: (self, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices

- Kind: method
- Signature: (self, optDevicesLayouts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevicesLayouts"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__computeWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames

- Kind: method
- Signature: (self, effectGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectGroup"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getExtDataValue

- Kind: method
- Signature: (self, extData, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extData", 
      "key"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__get_boundingRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "vehMode", 
      "vehType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__installGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunID", 
      "turretPositionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__selectBestHull

- Kind: method
- Signature: (self, turrets, chassis)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "turrets", 
      "chassis"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__selectTurretForGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunID", 
      "turretPositionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__setHullAndCall

- Kind: method
- Signature: (self, hullDescr, callable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hullDescr", 
      "callable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex

- Kind: method
- Signature: (self, shotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition

- Kind: method
- Signature: (self, gunShotPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunShotPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos

- Kind: method
- Signature: (self, turretPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "turretPosition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__updateAttributes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onAnyApp", 
      "updateDescrAttrs"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._rebuildOptDevSlotsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._updateSupplySlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.activeGunShotIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.activeGunShotPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.activeTurretPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.applyDescrModifyAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.applyModificationsAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.applyOptDevFactorsForAspect

- Kind: method
- Signature: (self, factors, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "factors", 
      "aspect"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.applyOptionalDevicesMiscAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.boundingRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.chassisCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.clipReloadExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.computeBaseInvisibility

- Kind: method
- Signature: (self, crewFactor, camouflageId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "crewFactor", 
      "camouflageId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.customRoleSlotTypeId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.defaultMaxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getComponentsByType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeName", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getCost

- Kind: method
- Signature: (self, itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemPrices"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getHitTesterManagers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getMaxRepairCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getModificationsFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getOptDevSupplySlot

- Kind: method
- Signature: (self, optDevCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevCompDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getPostProgressionDynAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getPostProgressionModifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getSlotPrefabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "outfit", 
      "styleName"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.gunReloadExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasAutoSiegeMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasBurnout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasBurst

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasDualAccuracy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasHydraulicChassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasRocketAcceleration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasSiegeMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasStagedJetBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasTurboshaftEngine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasWheeledDash

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.installComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.installCustomRoleSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "customRoleSlotTypeId", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.installEnhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enhancements", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.installModifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modificationIDs", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.installOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevSequence"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.installOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "slotIdx", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.installTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "turretCompactDescr", 
      "gunCompactDescr", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isAutoShootGunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isDualgunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isPitchHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isTwinGunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isUnlimitedClipVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isWheeledOnMoveRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isWheeledOnSpotRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isWheeledVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isYawHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.iterOptDevsWithSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.keepPrereqs

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.makeCompactDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.maxHullAimingPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.mayInstallComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "positionIndex", 
      "optDevicesLayouts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.mayInstallOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevSequence"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.mayInstallOptionalDevice

- Kind: method
- Signature: (self, compactDescr, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.mayInstallTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "turretCompactDescr", 
      "gunCompactDescr", 
      "positionIndex", 
      "optDevicesLayouts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.maySwapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.minHullAimingPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.modifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.objectSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.onSiegeStateChanged

- Kind: method
- Signature: (self, siegeMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "siegeMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.prerequisites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newPhysic", 
      "styleName"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.rebuildAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.removeOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIdx", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.rollingFriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.setCamouflage

- Kind: method
- Signature: (self, position, camouflageID, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "camouflageID", 
      "startTime", 
      "durationDays"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.setPlayerEmblem

- Kind: method
- Signature: (self, position, emblemID, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "emblemID", 
      "startTime", 
      "durationDays"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.setPlayerInscription

- Kind: method
- Signature: (self, position, inscriptionID, startTime, durationDays, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "position", 
      "inscriptionID", 
      "startTime", 
      "durationDays", 
      "color"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.shootExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor"
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.swapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl._logger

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

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.getOutfitComponent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "outfitCD", 
      "vehicleDescriptor", 
      "seasonType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/camouflages.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.itervalues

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
    "first_line": 328, 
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

- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController._DefaultAppearanceCacheController__cacheVehicle (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController._addListeners (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController._cacheAllVehicles (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController._cachePlayerGroupVehicles (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController._onPlayerGroupsUpdated (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController._precache (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController._removeListeners (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController._setCacheAppearanceFunc (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.getAppearance (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.reloadAppearance (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.DefaultAppearanceCacheController — INHERITS → gui.battle_control.arena_info.interfaces.IAppearanceCacheController (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController._addListeners (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController._removeListeners (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController._updateSpawnList (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController.collectPrerequisitesForEventBattle (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController.updateSpawnList (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController — INHERITS → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelStates — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams._asdict (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams._make (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams._replace (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams.attachments (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams.skin (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams.state (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.ModelsSetParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit._construct (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit._validateVehicle (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.adjust (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.clear (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.containers (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.copy (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.customizationDisplayType (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.diff (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.discard (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.getContainer (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.has (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.invalidate (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.invalidateItemsCounter (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.isEmpty (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.isEqual (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.items (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.itemsFull (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.pack (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.patch (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.removePreview (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.removeStyle (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.setContainer (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.setProgressionLevel (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.setSerialNumber (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.slots (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.slotsData (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.chassis (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.gun (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.hull (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.id (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.itemsCounter (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.misc (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.modelsSet (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.progressionLevel (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.serialNumber (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.style (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.turret (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit.vehicleCD (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.Outfit — INHERITS → gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.getState (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.getStateParams (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isDamagedModel (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isExplodedModel (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isUndamagedModel (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.update (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.effect (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isAlive (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isCrewActive (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isCrewDeath (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isCurrentModelDamaged (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isCurrentModelExploded (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isCurrentModelUndamaged (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.isSubmersionDeath (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.modelState (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState.state (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDamageState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__applyExternalData (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__computeWeight (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getExtDataValue (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__get_boundingRadius (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__installGun (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__selectBestHull (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__selectTurretForGun (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__setHullAndCall (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__updateAttributes (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._rebuildOptDevSlotsMap (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor._updateSupplySlots (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.applyDescrModifyAttrs (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.applyModificationsAttrs (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.applyOptDevFactorsForAspect (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.applyOptionalDevicesMiscAttrs (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.computeBaseInvisibility (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getComponentsByType (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getCost (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getDevices (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getHitTesterManagers (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getMaxRepairCost (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getModificationsFilter (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getOptDevSupplySlot (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getPostProgressionDynAttrs (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getPostProgressionModifications (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getShot (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.getSlotPrefabs (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasTag (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.installComponent (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.installCustomRoleSlot (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.installEnhancements (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.installModifications (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.installTurret (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.iterOptDevsWithSlots (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.keepPrereqs (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.makeCompactDescr (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.mayInstallComponent (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.mayInstallOptDevsSequence (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.mayInstallOptionalDevice (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.mayInstallTurret (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.maySwapOptionalDevice (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.prerequisites (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.setCamouflage (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.setPlayerEmblem (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.setPlayerInscription (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.swapOptionalDevice (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.activeGunShotIndex (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.activeGunShotPosition (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.activeTurretPosition (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.boundingRadius (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.chassisCfg (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.clipReloadExtraName (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.customRoleSlotTypeId (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.defaultMaxHealth (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.gunReloadExtraName (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasAutoSiegeMode (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasBurnout (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasBurst (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasCharge (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasDualAccuracy (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasHydraulicChassis (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasRocketAcceleration (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasSiegeMode (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasSpeedometer (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasStagedJetBoosters (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasTurboshaftEngine (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.hasWheeledDash (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isAutoShootGunVehicle (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isDualgunVehicle (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isHullAimingAvailable (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isPitchHullAimingAvailable (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isTrackWithinTrack (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isTwinGunVehicle (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isUnlimitedClipVehicle (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isWheeledOnMoveRotation (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isWheeledOnSpotRotation (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isWheeledVehicle (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.isYawHullAimingAvailable (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.maxHealth (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.maxHullAimingPitch (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.minHullAimingPitch (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.modifications (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.objectSlots (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.role (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.rollingFriction (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor.shootExtraName (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.VehicleDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl — IMPORTS → vehicle_systems.camouflages (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl — IMPORTS → vehicle_systems.model_assembler (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:00Z | runtime_introspection | Read-only REPL inventory: 197 symbols and 198 relationships.
