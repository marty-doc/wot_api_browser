# gui.game_control.hangar_switch_controller runtime API

- Module: gui.game_control.hangar_switch_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:33Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### gui.game_control.hangar_switch_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_HANGAR_SCENE", 
    "DefaultHangarSpaceConfig", 
    "EVENT_BUS_SCOPE", 
    "ErrorFlags", 
    "Event", 
    "FUNCTIONAL_FLAG", 
    "HangarSpaceSwitchController", 
    "IGlobalListener", 
    "IHangarSpace", 
    "IHangarSpaceReloader", 
    "IHangarSpaceSwitchController", 
    "ResMgr", 
    "SERVER_CMD_CHANGE_HANGAR", 
    "SERVER_CMD_CHANGE_HANGAR_ALT", 
    "SERVER_CMD_CHANGE_HANGAR_PREM", 
    "SceneSpaceConfig", 
    "SoftException", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_clientHangarSpaceOverride", 
    "g_eventBus", 
    "g_playerEvents", 
    "getDefaultHangarPath", 
    "getHangarFullVisibilityMask", 
    "json", 
    "logging", 
    "nextTick"
  ]
}

### gui.game_control.hangar_switch_controller.DEFAULT_HANGAR_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "discardSpaceIdOverride", 
    "discardVisibilityMaskOverride", 
    "getHangarSpaceId", 
    "getVisibilityMask", 
    "setSpaceIdOverride", 
    "setVisibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.discardSpaceIdOverride

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.discardVisibilityMaskOverride

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.getHangarSpaceId

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.getVisibilityMask

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.setSpaceIdOverride

- Kind: method
- Signature: (self, isPremium, newId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "newId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.setVisibilityMask

- Kind: method
- Signature: (self, isPremium, visibilityMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "visibilityMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.EVENT_BUS_SCOPE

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

### gui.game_control.hangar_switch_controller.ErrorFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALREADY_PROCESSING_RELOAD", 
    "DUPLICATE_REQUEST", 
    "HANGAR_NOT_READY", 
    "INVALID_NAME", 
    "NONE", 
    "SPACE_PATH_NOT_INITED", 
    "WAITING_FOR_SPACE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.hangar_switch_controller.FUNCTIONAL_FLAG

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

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_clear", 
    "_delayedProcessChange", 
    "_onEventNotificationsChanged", 
    "_onSpaceCreatedCallback", 
    "_readHangarSceneSpaceSettings", 
    "fini", 
    "hangarSpace", 
    "hangarSpaceReloader", 
    "hangarSpaceUpdate", 
    "init", 
    "lockHangarOverride", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "processPossibleSceneChange"
  ], 
  "bases": [
    "skeletons.gui.game_control.IHangarSpaceSwitchController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._delayedProcessChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._onEventNotificationsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._onSpaceCreatedCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._readHangarSceneSpaceSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.hangarSpaceUpdate

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.lockHangarOverride

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.processPossibleSceneChange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.IGlobalListener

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

### gui.game_control.hangar_switch_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IGlobalListener", 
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

### gui.game_control.hangar_switch_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IGlobalListener", 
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

### gui.game_control.hangar_switch_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IGlobalListener", 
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

### gui.game_control.hangar_switch_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IGlobalListener", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace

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

### gui.game_control.hangar_switch_controller.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

### gui.game_control.hangar_switch_controller.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

### gui.game_control.hangar_switch_controller.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

### gui.game_control.hangar_switch_controller.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

### gui.game_control.hangar_switch_controller.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

### gui.game_control.hangar_switch_controller.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

### gui.game_control.hangar_switch_controller.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

### gui.game_control.hangar_switch_controller.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

### gui.game_control.hangar_switch_controller.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

### gui.game_control.hangar_switch_controller.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace", 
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

### gui.game_control.hangar_switch_controller.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

### gui.game_control.hangar_switch_controller.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

### gui.game_control.hangar_switch_controller.IHangarSpaceReloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "changeHangarSpace", 
    "destroy", 
    "hangarSpacePath", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.hangar_switch_controller.IHangarSpaceReloader.changeHangarSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpaceReloader", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "spaceName", 
      "visibilityMask", 
      "waitingMessage", 
      "backgroundImage", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.IHangarSpaceReloader.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpaceReloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.IHangarSpaceReloader.hangarSpacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpaceReloader"
}

### gui.game_control.hangar_switch_controller.IHangarSpaceReloader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpaceReloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController.hangarSpaceUpdate

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController.lockHangarOverride

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.SERVER_CMD_CHANGE_HANGAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.hangar_switch_controller.SERVER_CMD_CHANGE_HANGAR_ALT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.hangar_switch_controller.SERVER_CMD_CHANGE_HANGAR_PREM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.hangar_switch_controller.SceneSpaceConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "discardSpaceIdOverride", 
    "discardVisibilityMaskOverride", 
    "getHangarSpaceId", 
    "getVisibilityMask", 
    "setSpaceIdOverride", 
    "setVisibilityMask", 
    "waitingBackground", 
    "waitingMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.hangar_switch_controller.SceneSpaceConfig.discardSpaceIdOverride

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.SceneSpaceConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.SceneSpaceConfig.discardVisibilityMaskOverride

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.SceneSpaceConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.SceneSpaceConfig.getHangarSpaceId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.SceneSpaceConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.SceneSpaceConfig.getVisibilityMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.SceneSpaceConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.SceneSpaceConfig.setSpaceIdOverride

- Kind: method
- Signature: (self, newId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.SceneSpaceConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.SceneSpaceConfig.setVisibilityMask

- Kind: method
- Signature: (self, visibilityMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_switch_controller.SceneSpaceConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visibilityMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_switch_controller.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.SceneSpaceConfig.waitingBackground

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.SceneSpaceConfig"
}

### gui.game_control.hangar_switch_controller.SceneSpaceConfig.waitingMessage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.SceneSpaceConfig"
}

### gui.game_control.hangar_switch_controller.SoftException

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

### gui.game_control.hangar_switch_controller._logger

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

### gui.game_control.hangar_switch_controller.g_clientHangarSpaceOverride

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.ClientHangarSpace._ClientHangarSpacePathOverride"
}

### gui.game_control.hangar_switch_controller.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.game_control.hangar_switch_controller.getDefaultHangarPath

- Kind: function
- Signature: (isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ClientHangarSpace.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.getHangarFullVisibilityMask

- Kind: function
- Signature: (spacePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "spacePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ClientHangarSpace.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_switch_controller.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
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

- gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig — DECLARES_METHOD → gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.clear (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig — DECLARES_METHOD → gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.discardSpaceIdOverride (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig — DECLARES_METHOD → gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.discardVisibilityMaskOverride (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig — DECLARES_METHOD → gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.getHangarSpaceId (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig — DECLARES_METHOD → gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.getVisibilityMask (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig — DECLARES_METHOD → gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.setSpaceIdOverride (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig — DECLARES_METHOD → gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.setVisibilityMask (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.ErrorFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController — DECLARES_METHOD → gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._clear (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController — DECLARES_METHOD → gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._delayedProcessChange (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController — DECLARES_METHOD → gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._onEventNotificationsChanged (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController — DECLARES_METHOD → gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._onSpaceCreatedCallback (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController — DECLARES_METHOD → gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._readHangarSceneSpaceSettings (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController — DECLARES_METHOD → gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.fini (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController — DECLARES_METHOD → gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController — DECLARES_METHOD → gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.init (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController — DECLARES_METHOD → gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController — DECLARES_METHOD → gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController — DECLARES_METHOD → gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.onDisconnected (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController — DECLARES_METHOD → gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.onLobbyInited (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController — DECLARES_METHOD → gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController — DECLARES_METHOD → gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.processPossibleSceneChange (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController — INHERITS → skeletons.gui.game_control.IHangarSpaceSwitchController (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.IHangarSpaceReloader — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpaceReloader.changeHangarSpace (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpaceReloader — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpaceReloader.destroy (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpaceReloader — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpaceReloader.init (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpaceReloader — DECLARES_PROPERTY → gui.game_control.hangar_switch_controller.IHangarSpaceReloader.hangarSpacePath (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpaceReloader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.destroy (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.init (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_switch_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_switch_controller.IHangarSpace.inited (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_switch_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_switch_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_switch_controller.IHangarSpace.isPremium (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_switch_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_switch_controller.IHangarSpace.space (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_switch_controller.IHangarSpace.spaceID (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_switch_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_switch_controller.IHangarSpace.spacePath (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_switch_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_switch_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig — DECLARES_METHOD → gui.game_control.hangar_switch_controller.SceneSpaceConfig.discardSpaceIdOverride (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig — DECLARES_METHOD → gui.game_control.hangar_switch_controller.SceneSpaceConfig.discardVisibilityMaskOverride (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig — DECLARES_METHOD → gui.game_control.hangar_switch_controller.SceneSpaceConfig.getHangarSpaceId (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig — DECLARES_METHOD → gui.game_control.hangar_switch_controller.SceneSpaceConfig.getVisibilityMask (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig — DECLARES_METHOD → gui.game_control.hangar_switch_controller.SceneSpaceConfig.setSpaceIdOverride (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig — DECLARES_METHOD → gui.game_control.hangar_switch_controller.SceneSpaceConfig.setVisibilityMask (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig — DECLARES_PROPERTY → gui.game_control.hangar_switch_controller.SceneSpaceConfig.waitingBackground (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig — DECLARES_PROPERTY → gui.game_control.hangar_switch_controller.SceneSpaceConfig.waitingMessage (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.game_control.hangar_switch_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.hangar_switch_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.hangar_switch_controller — EXPOSES_RUNTIME_INSTANCE → gui.ClientHangarSpace._ClientHangarSpacePathOverride (Instance found in module global namespace)
- gui.game_control.hangar_switch_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.hangar_switch_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.hangar_switch_controller — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.game_control.hangar_switch_controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.game_control.hangar_switch_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.hangar_switch_controller — IMPORTS → json (Runtime module namespace reference)
- gui.game_control.hangar_switch_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:33Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 96 relationships.
