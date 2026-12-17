# gui.impl.lobby.maps_training.maps_training_view runtime API

- Module: gui.impl.lobby.maps_training.maps_training_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:09Z
- Symbols: 594
- Resources: 0

## Runtime symbols

### gui.impl.lobby.maps_training.maps_training_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "ArenaType", 
    "BigWorld", 
    "CachedBlur", 
    "CameraMovementStates", 
    "ClientSelectableCameraObject", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GUI_SETTINGS", 
    "IGlobalListener", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "IMapsTrainingController", 
    "MAPS_TRAINING_SOUND_SPACE", 
    "MapsTrainingBaseView", 
    "MapsTrainingGroupModel", 
    "MapsTrainingMapModel", 
    "MapsTrainingMinimapPoint", 
    "MapsTrainingScenarioModel", 
    "MapsTrainingView", 
    "MapsTrainingViewModel", 
    "Math", 
    "Point", 
    "R", 
    "SCENARIO_INDEXES", 
    "Scenario", 
    "ScenarioTooltip", 
    "StateIdsObserver", 
    "TacticalMapsConfigReader", 
    "TankNodeNames", 
    "Team", 
    "VEHICLE_CLASSES_ORDER", 
    "VEHICLE_TYPE", 
    "VIEW_ALIAS", 
    "Vehicle", 
    "Waiting", 
    "_MapsTrainingStatesObserver", 
    "backport", 
    "dependency", 
    "events", 
    "fillMenuSharedItems", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "getDefaultBonusPacker", 
    "getLobbyStateMachine", 
    "getNonQuestBonuses", 
    "getViewProjectionMatrix", 
    "navigateTo", 
    "vehicles"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.CachedBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.CachedBlur._CachedBlur__updateRects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.CachedBlur.addRect

- Kind: method
- Signature: (self, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.CachedBlur.changeRect

- Kind: method
- Signature: (self, rectId, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.CachedBlur", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rectId", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.CachedBlur.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.CachedBlur"
}

### gui.impl.lobby.maps_training.maps_training_view.CachedBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.CachedBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.CachedBlur.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.CachedBlur"
}

### gui.impl.lobby.maps_training.maps_training_view.CachedBlur.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.CachedBlur.removeRect

- Kind: method
- Signature: (self, rectId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rectId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.CameraMovementStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.deselectAll

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onDeselect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "instantly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject"
}

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.switchCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "clickedObject", 
      "cameraName", 
      "instantly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.EVENT_BUS_SCOPE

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

### gui.impl.lobby.maps_training.maps_training_view.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.impl.lobby.maps_training.maps_training_view.IGlobalListener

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

### gui.impl.lobby.maps_training.maps_training_view.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IGlobalListener", 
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

### gui.impl.lobby.maps_training.maps_training_view.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IGlobalListener", 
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

### gui.impl.lobby.maps_training.maps_training_view.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IGlobalListener", 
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

### gui.impl.lobby.maps_training.maps_training_view.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IGlobalListener", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace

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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace", 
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

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_view.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IItemsCache"
}

### gui.impl.lobby.maps_training.maps_training_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IItemsCache"
}

### gui.impl.lobby.maps_training.maps_training_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IItemsCache"
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext"
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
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
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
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
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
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
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext"
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "onEnter", 
    "onExit", 
    "onUpdated", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.getPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3069, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.getSelectedMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3030, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.getSelectedTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3036, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.isMapsTrainingEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.isMapsTrainingPrbActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.onEnter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.onExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.preferences

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.requestInitialDataFromServer

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3054, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.selectMapsTrainingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.setExitSoundState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.setSelectedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.setSelectedTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.setSelectedVehicle

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.showMapsTrainingQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.updateSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3039, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MAPS_TRAINING_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BACKGROUND_ALPHA", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "_onMouseOver3dScene", 
    "_onMoveSpace", 
    "_removeListeners", 
    "appLoader", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_base_view.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_base_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_base_view.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_base_view.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._onMouseOver3dScene

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_base_view.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._onMoveSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_base_view.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_base_view.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView"
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getGroupId", 
    "getGroupTitle", 
    "getIsGroupDisabled", 
    "setGroupId", 
    "setGroupTitle", 
    "setIsGroupDisabled"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_group_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.getGroupId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_group_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.getGroupTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_group_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.getIsGroupDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_group_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.setGroupId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_group_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.setGroupTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_group_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.setIsGroupDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_group_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getGroupId", 
    "getId", 
    "getImage", 
    "getIsCompleted", 
    "getIsEnabled", 
    "getTitle", 
    "setGroupId", 
    "setId", 
    "setImage", 
    "setIsCompleted", 
    "setIsEnabled", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_map_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getGroupId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_map_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_map_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_map_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_map_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_map_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_map_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setGroupId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_map_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_map_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_map_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setIsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_map_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_map_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_map_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "POINT_TYPE_BASE", 
    "POINT_TYPE_DEFAULT", 
    "POINT_TYPE_ENEMY_BASE", 
    "_initialize", 
    "getId", 
    "getIsLeft", 
    "getIsShowTooltip", 
    "getPositionX", 
    "getPositionY", 
    "getTextKeys", 
    "getTextKeysType", 
    "getTooltipImage", 
    "getType", 
    "setId", 
    "setIsLeft", 
    "setIsShowTooltip", 
    "setPositionX", 
    "setPositionY", 
    "setTextKeys", 
    "setTooltipImage", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getIsLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getIsShowTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getPositionX

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getPositionY

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getTextKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getTextKeysType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getTooltipImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setIsLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setIsShowTooltip

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setPositionX

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setPositionY

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setTextKeys

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setTooltipImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_minimap_point.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getIsComplete", 
    "getRewards", 
    "getRewardsType", 
    "getScenarioNum", 
    "getTeam", 
    "getVehicleType", 
    "setIsComplete", 
    "setRewards", 
    "setScenarioNum", 
    "setTeam", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_scenario_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getIsComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_scenario_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_scenario_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_scenario_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getScenarioNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_scenario_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_scenario_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_scenario_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.setIsComplete

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_scenario_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_scenario_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.setScenarioNum

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_scenario_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.setTeam

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_scenario_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_scenario_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_DEFAULT_MAP_DIFFICULTY", 
    "_DISABLED_MAP_GROUP_ID", 
    "_MAX_MAP_DIFFICULTY", 
    "_MEDIUM_TANK_OFFSET", 
    "_MapsTrainingView__account", 
    "_MapsTrainingView__blur", 
    "_MapsTrainingView__blurRectId", 
    "_MapsTrainingView__checkCamera", 
    "_MapsTrainingView__clickInfoHandler", 
    "_MapsTrainingView__createPointModel", 
    "_MapsTrainingView__ctxShowAnimation", 
    "_MapsTrainingView__ctxSide", 
    "_MapsTrainingView__ctxVehicleType", 
    "_MapsTrainingView__fillBonusArray", 
    "_MapsTrainingView__fillData", 
    "_MapsTrainingView__filterChangeHandler", 
    "_MapsTrainingView__finalizationInProgress", 
    "_MapsTrainingView__getRewards", 
    "_MapsTrainingView__getScenarioConfig", 
    "_MapsTrainingView__getTargets", 
    "_MapsTrainingView__getVehicleForScenario", 
    "_MapsTrainingView__initFromCtx", 
    "_MapsTrainingView__isDataLoaded", 
    "_MapsTrainingView__mapsConfig", 
    "_MapsTrainingView__markerPosOffset", 
    "_MapsTrainingView__onBack", 
    "_MapsTrainingView__onBlurRectUpdated", 
    "_MapsTrainingView__onClose", 
    "_MapsTrainingView__onNavigationChanged", 
    "_MapsTrainingView__onPreviewVehicleChangeStarted", 
    "_MapsTrainingView__onPreviewVehicleChanged", 
    "_MapsTrainingView__onScenarioSelect", 
    "_MapsTrainingView__onSelect", 
    "_MapsTrainingView__packer", 
    "_MapsTrainingView__preferences", 
    "_MapsTrainingView__selectScenario", 
    "_MapsTrainingView__selectedMap", 
    "_MapsTrainingView__selectedScenario", 
    "_MapsTrainingView__switchCamera", 
    "_MapsTrainingView__tick", 
    "_MapsTrainingView__tickCallback", 
    "_MapsTrainingView__tooltipData", 
    "_MapsTrainingView__updateAllSelections", 
    "_MapsTrainingView__updateMarkerPosition", 
    "_MapsTrainingView__updateMenuItems", 
    "_MapsTrainingView__updateSelectedMap", 
    "_MapsTrainingView__updateSelectedScenario", 
    "_SCENARIO_COUNT", 
    "_TACTICAL_MAPS_CONFIG_PATH", 
    "_UPDATE_TICK_RATE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoaded", 
    "_onLoading", 
    "_removeListeners", 
    "createToolTip", 
    "createToolTipContent", 
    "hangarSpace", 
    "itemsCache", 
    "lobbyContext", 
    "mapsTrainingController", 
    "worldToScreenPos"
  ], 
  "bases": [
    "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__checkCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__clickInfoHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__createPointModel

- Kind: method
- Signature: (pointId, textKeys, isLeft, tooltipImage, position, pointType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "pointId", 
      "textKeys", 
      "isLeft", 
      "tooltipImage", 
      "position", 
      "pointType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__fillBonusArray

- Kind: method
- Signature: (self, bonusArray, bonusesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusArray", 
      "bonusesData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__fillData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__filterChangeHandler

- Kind: method
- Signature: (self, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "kwargs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__getRewards

- Kind: method
- Signature: (self, geometryID, stage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "geometryID", 
      "stage"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__getScenarioConfig

- Kind: method
- Signature: (self, vehType, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__getTargets

- Kind: method
- Signature: (self, scenario)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scenario"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__getVehicleForScenario

- Kind: method
- Signature: (self, scenario)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scenario"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__initFromCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onBlurRectUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onNavigationChanged

- Kind: method
- Signature: (self, selectedMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedMap"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onPreviewVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onPreviewVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onScenarioSelect

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onSelect

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__selectScenario

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__switchCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__updateAllSelections

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__updateMarkerPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__updateMenuItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__updateSelectedMap

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__updateSelectedScenario

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView.worldToScreenPos

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worldPos"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_initialize", 
    "getGroups", 
    "getGroupsType", 
    "getIncompleteFilter", 
    "getIsDataLoaded", 
    "getIsMapSelected", 
    "getMaps", 
    "getMapsType", 
    "getMenuItems", 
    "getMenuItemsType", 
    "getModeId", 
    "getModeName", 
    "getSelectedMapModelType", 
    "getTitleFilter", 
    "getVehicleMarkerType", 
    "onBack", 
    "onBlurRectUpdated", 
    "onClose", 
    "onFilteringChange", 
    "onInfoClicked", 
    "onMouseOver3dScene", 
    "onMoveSpace", 
    "onNavigate", 
    "onScenarioSelect", 
    "onSelect", 
    "selectedMapModel", 
    "setGroups", 
    "setIncompleteFilter", 
    "setIsDataLoaded", 
    "setIsMapSelected", 
    "setMaps", 
    "setMenuItems", 
    "setModeId", 
    "setModeName", 
    "setTitleFilter", 
    "vehicleMarker"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getGroupsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getIncompleteFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getIsDataLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getIsMapSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getMaps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getMapsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getMenuItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getMenuItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getModeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getModeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getSelectedMapModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getTitleFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getVehicleMarkerType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.selectedMapModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel"
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setGroups

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setIncompleteFilter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setIsDataLoaded

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setIsMapSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setMaps

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setMenuItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setModeId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setModeName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setTitleFilter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_view_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.vehicleMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel"
}

### gui.impl.lobby.maps_training.maps_training_view.Point

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Point(id, textKeys, position, tooltipImage, isLeft)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "isLeft", 
    "position", 
    "textKeys", 
    "tooltipImage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.Point._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Point", 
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

### gui.impl.lobby.maps_training.maps_training_view.Point._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Point object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Point", 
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

### gui.impl.lobby.maps_training.maps_training_view.Point._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Point object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Point", 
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

### gui.impl.lobby.maps_training.maps_training_view.Point.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Point"
}

### gui.impl.lobby.maps_training.maps_training_view.Point.isLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Point"
}

### gui.impl.lobby.maps_training.maps_training_view.Point.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Point"
}

### gui.impl.lobby.maps_training.maps_training_view.Point.textKeys

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Point"
}

### gui.impl.lobby.maps_training.maps_training_view.Point.tooltipImage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Point"
}

### gui.impl.lobby.maps_training.maps_training_view.Scenario

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Scenario(team, vehicleType)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "team", 
    "vehicleType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.Scenario._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Scenario", 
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

### gui.impl.lobby.maps_training.maps_training_view.Scenario._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Scenario object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Scenario", 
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

### gui.impl.lobby.maps_training.maps_training_view.Scenario._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Scenario object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Scenario", 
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

### gui.impl.lobby.maps_training.maps_training_view.Scenario.team

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Scenario"
}

### gui.impl.lobby.maps_training.maps_training_view.Scenario.vehicleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Scenario"
}

### gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/scenario_tooltip.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip"
}

### gui.impl.lobby.maps_training.maps_training_view.StateIdsObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_stateIDs", 
    "getStateIDs", 
    "isObservingState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.StateIdsObserver.getStateIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.StateIdsObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.StateIdsObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.StateIdsObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.TacticalMapsConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "readXml"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.TacticalMapsConfigReader.readXml

- Kind: method
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.TacticalMapsConfigReader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_tactical_maps_config.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.TankNodeNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.Team

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Team(position, tooltipImage, isLeft, scenarioPoints)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isLeft", 
    "position", 
    "scenarioPoints", 
    "tooltipImage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.Team._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Team", 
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

### gui.impl.lobby.maps_training.maps_training_view.Team._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Team object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Team", 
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

### gui.impl.lobby.maps_training.maps_training_view.Team._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Team object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Team", 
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

### gui.impl.lobby.maps_training.maps_training_view.Team.isLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Team"
}

### gui.impl.lobby.maps_training.maps_training_view.Team.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Team"
}

### gui.impl.lobby.maps_training.maps_training_view.Team.scenarioPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Team"
}

### gui.impl.lobby.maps_training.maps_training_view.Team.tooltipImage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Team"
}

### gui.impl.lobby.maps_training.maps_training_view.VEHICLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL_TEAMS", 
    "ALL_TYPES", 
    "HEAVY", 
    "MEDIUM", 
    "OFFSET", 
    "TEAM1", 
    "TEAM2"
  ], 
  "bases": []
}

### gui.impl.lobby.maps_training.maps_training_view.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view._MapsTrainingStatesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_MapsTrainingStatesObserver__mapsTrainingCtrl", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.StateIdsObserver"
  ]
}

### gui.impl.lobby.maps_training.maps_training_view._MapsTrainingStatesObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view._MapsTrainingStatesObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_view.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.fillMenuSharedItems

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "menuData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/utils.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.getDefaultBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "bonusesDict", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.getViewProjectionMatrix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_view.navigateTo

- Kind: function
- Signature: (args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/utils.py", 
    "first_line": 151, 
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

- gui.impl.lobby.maps_training.maps_training_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.CachedBlur.addRect (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.CachedBlur.changeRect (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.CachedBlur.disable (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.CachedBlur.enable (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.CachedBlur.fini (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.CachedBlur.removeRect (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.CachedBlur.config (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.CachedBlur.enabled (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.CameraMovementStates — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.setState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.state (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.Event — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Event.clear (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.reset (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._addListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._onMouseOver3dScene (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._onMoveSpace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.getGroupId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.getGroupTitle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.getIsGroupDisabled (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.setGroupId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.setGroupTitle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.setIsGroupDisabled (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getGroupId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getImage (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getIsCompleted (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getIsEnabled (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setGroupId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setImage (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setIsCompleted (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setIsEnabled (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getIsLeft (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getIsShowTooltip (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getPositionX (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getPositionY (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getTextKeys (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getTextKeysType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getTooltipImage (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setIsLeft (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setIsShowTooltip (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setPositionX (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setPositionY (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setTextKeys (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setTooltipImage (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getIsComplete (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getScenarioNum (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getTeam (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.setIsComplete (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.setScenarioNum (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.setTeam (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getGroups (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getGroupsType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getIncompleteFilter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getIsDataLoaded (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getIsMapSelected (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getMaps (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getMapsType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getMenuItems (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getMenuItemsType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getModeId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getModeName (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getSelectedMapModelType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getTitleFilter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getVehicleMarkerType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setGroups (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setIncompleteFilter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setIsDataLoaded (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setIsMapSelected (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setMaps (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setMenuItems (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setModeId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setModeName (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setTitleFilter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.selectedMapModel (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.vehicleMarker (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__checkCamera (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__clickInfoHandler (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__createPointModel (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__fillBonusArray (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__fillData (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__filterChangeHandler (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__getRewards (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__getScenarioConfig (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__getTargets (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__getVehicleForScenario (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__initFromCtx (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onBack (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onBlurRectUpdated (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onClose (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onNavigationChanged (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onPreviewVehicleChangeStarted (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onPreviewVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onScenarioSelect (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onSelect (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__selectScenario (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__switchCamera (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__tick (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__updateAllSelections (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__updateMarkerPosition (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__updateMenuItems (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__updateSelectedMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__updateSelectedScenario (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._getEvents (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView.worldToScreenPos (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — INHERITS → gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.Point — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Point._asdict (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Point — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Point._make (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Point — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Point._replace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Point — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Point.id (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Point — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Point.isLeft (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Point — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Point.position (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Point — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Point.textKeys (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Point — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Point.tooltipImage (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Point — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.Scenario — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Scenario._asdict (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Scenario — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Scenario._make (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Scenario — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Scenario._replace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Scenario — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Scenario.team (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Scenario — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Scenario.vehicleType (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Scenario — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.StateIdsObserver — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.StateIdsObserver.getStateIDs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.StateIdsObserver — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.StateIdsObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.StateIdsObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.TacticalMapsConfigReader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.TacticalMapsConfigReader.readXml (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.TacticalMapsConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.TankNodeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.Team — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Team._asdict (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Team — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Team._make (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Team — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Team._replace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Team — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Team.isLeft (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Team — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Team.position (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Team — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Team.scenarioPoints (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Team — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Team.tooltipImage (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Team — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._buildCrew (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._compare (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._getShortInfo (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._mayPurchase (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle._sortByType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.clearCustomState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.copyCrew (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAnchors (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCustomState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getMechanics (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getOutfit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getRentPackage (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasLockMode (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasOutfit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasStyle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.initCrew (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.installPostProgression (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isGroupReady (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.mayRent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.mayRestore (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.setCustomState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Vehicle.setOutfits (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.battleAbilities (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.battleBoosters (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.bonuses (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.buyPrices (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.canSell (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.canTradeIn (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.canTradeOff (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.chassis (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.clanLock (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.compactDescr (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.consumables (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.crew (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.crewIndices (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.discountPercentage (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.engine (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.fuelTank (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.fullDescription (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.groupIDs (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.gun (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasConsumables (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasCrew (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasShells (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasTurrets (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.health (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.icon (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.iconContour (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.iconSmall (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.iconUnique (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.invID (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAlive (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isBroken (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCollectible (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCrewFull (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isDisabled (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isElite (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isEvent (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isExternalRent (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isFavorite (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isFullyElite (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isInBattle (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isInUnit (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isLocked (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isModeHidden (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isObserver (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPremium (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPurchased (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRentable (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRented (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isScout (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSecret (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSelected (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSpecial (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTelecom (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isUnique (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isWotPlus (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.isXPToTman (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.lastCrew (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.level (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.lock (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.longUserName (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.minRentDuration (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.minRentPrice (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.miscAttrs (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.modelState (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.modules (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.name (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.optDevices (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.outfits (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.postProgression (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.radio (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentCompensation (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentPackages (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.repairCost (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.restorePrice (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.role (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.roleActions (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.roleLabel (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.searchableUserName (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.settings (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.setupLayouts (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.shells (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.shortUserName (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.tags (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.turret (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.type (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.typeDescr (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.typeUserName (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.unlockedBy (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.userName (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_view.Vehicle.xp (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view._MapsTrainingStatesObserver — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_view._MapsTrainingStatesObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view._MapsTrainingStatesObserver — INHERITS → frameworks_common.state_machine.observers.StateIdsObserver (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.impl.lobby.maps_training.maps_training_view — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.impl.lobby.maps_training.maps_training_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.maps_training.maps_training_view — IMPORTS → ArenaType (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_view — IMPORTS → Math (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_view — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:09Z | runtime_introspection | Read-only REPL inventory: 594 symbols and 598 relationships.
