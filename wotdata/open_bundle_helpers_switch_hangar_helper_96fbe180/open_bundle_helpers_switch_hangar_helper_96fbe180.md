# open_bundle.helpers.switch_hangar_helper runtime API

- Module: open_bundle.helpers.switch_hangar_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:10:56Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### open_bundle.helpers.switch_hangar_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "FUNCTIONAL_FLAG", 
    "IGlobalListener", 
    "IHangarSpace", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "SwitchHangarHelper", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus"
  ]
}

### open_bundle.helpers.switch_hangar_helper.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.helpers.switch_hangar_helper.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### open_bundle.helpers.switch_hangar_helper.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### open_bundle.helpers.switch_hangar_helper.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

### open_bundle.helpers.switch_hangar_helper.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.helpers.switch_hangar_helper.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SwitchHangarHelper__hangarSpace", 
    "_SwitchHangarHelper__tryCallAction", 
    "isRandomPrbActive", 
    "onPrbEntitySwitched", 
    "selectRandomBattle", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper._SwitchHangarHelper__tryCallAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/switch_hangar_helper.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper.isRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/switch_hangar_helper.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/switch_hangar_helper.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/switch_hangar_helper.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/switch_hangar_helper.py", 
    "first_line": 17, 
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

- open_bundle.helpers.switch_hangar_helper.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IGlobalListener.startGlobalListening (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.destroy (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.getAnchorParams (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.init (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.refreshSpace (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.removeVehicle (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.spaceLoading (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.updateVehicle (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_PROPERTY → open_bundle.helpers.switch_hangar_helper.IHangarSpace.inited (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_PROPERTY → open_bundle.helpers.switch_hangar_helper.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_PROPERTY → open_bundle.helpers.switch_hangar_helper.IHangarSpace.isModelLoaded (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_PROPERTY → open_bundle.helpers.switch_hangar_helper.IHangarSpace.isPremium (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_PROPERTY → open_bundle.helpers.switch_hangar_helper.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_PROPERTY → open_bundle.helpers.switch_hangar_helper.IHangarSpace.space (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_PROPERTY → open_bundle.helpers.switch_hangar_helper.IHangarSpace.spaceID (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_PROPERTY → open_bundle.helpers.switch_hangar_helper.IHangarSpace.spaceInited (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_PROPERTY → open_bundle.helpers.switch_hangar_helper.IHangarSpace.spacePath (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_PROPERTY → open_bundle.helpers.switch_hangar_helper.IHangarSpace.videoCameraController (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — DECLARES_PROPERTY → open_bundle.helpers.switch_hangar_helper.IHangarSpace.visibilityMask (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper._SwitchHangarHelper__tryCallAction (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper.isRandomPrbActive (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper.onPrbEntitySwitched (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper.selectRandomBattle (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper — DECLARES_METHOD → open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper.stop (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper — IMPORTS → gui.shared.events (Runtime module namespace reference)
- open_bundle.helpers.switch_hangar_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:10:56Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 53 relationships.
