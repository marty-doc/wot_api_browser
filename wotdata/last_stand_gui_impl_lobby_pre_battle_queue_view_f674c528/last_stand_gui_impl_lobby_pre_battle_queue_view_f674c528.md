# last_stand.gui.impl.lobby.pre_battle_queue_view runtime API

- Module: last_stand.gui.impl.lobby.pre_battle_queue_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:00:49Z
- Symbols: 175
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.pre_battle_queue_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BaseView", 
    "CURRENT_QUEUE_TYPE_KEY", 
    "CameraRelatedEvents", 
    "DEFAULT_DIFFICULTY_MODIFIER", 
    "DifficultyItemModel", 
    "DifficultyTooltipView", 
    "EVENT_BUS_SCOPE", 
    "IAppLoader", 
    "IDifficultyLevelController", 
    "IItemsCache", 
    "ILSDifficultyMissionsController", 
    "LastStandSquadEntity", 
    "MS_IN_SECOND", 
    "POP_UP_CRITERIA", 
    "PRE_QUEUE_ENTER", 
    "PRE_QUEUE_EXIT", 
    "PreBattleQueueView", 
    "PreBattleQueueViewModel", 
    "QUEUE_TYPE_TO_DIFFICULTY_LEVEL", 
    "R", 
    "SFViewLoadParams", 
    "StateEnum", 
    "VIEW_ALIAS", 
    "VehicleInfoBlockModel", 
    "ViewFlags", 
    "ViewSettings", 
    "WindowLayer", 
    "_BACKGROUND_ALPHA", 
    "absolute_import", 
    "dependency", 
    "events", 
    "fillPrestigeEmblemModel", 
    "g_currentVehicle", 
    "g_eventBus", 
    "getFormattedMissionsList", 
    "getVehiclePrestige", 
    "hasVehiclePrestige", 
    "playSound", 
    "sf_lobby", 
    "time", 
    "typing"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onClose", 
    "_onEventDisabled", 
    "_onLoading", 
    "_subscribe", 
    "_unsubscribe", 
    "lsCtrl", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._onEventDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.CURRENT_QUEUE_TYPE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.CameraRelatedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DEFAULT_DIFFICULTY_MODIFIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getCompletedMissions", 
    "getIsLocked", 
    "getIsNew", 
    "getLevel", 
    "getMissionCount", 
    "getModifier", 
    "getState", 
    "setCompletedMissions", 
    "setIsLocked", 
    "setIsNew", 
    "setLevel", 
    "setMissionCount", 
    "setModifier", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/difficulty_item_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getCompletedMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/difficulty_item_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getIsLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/difficulty_item_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/difficulty_item_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/difficulty_item_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getMissionCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/difficulty_item_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/difficulty_item_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/difficulty_item_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setCompletedMissions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/difficulty_item_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setIsLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/difficulty_item_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/difficulty_item_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/difficulty_item_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setMissionCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/difficulty_item_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setModifier

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/difficulty_item_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/difficulty_item_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_DifficultyTooltipView__completedMissions", 
    "_DifficultyTooltipView__difficulty", 
    "_DifficultyTooltipView__isHangar", 
    "_DifficultyTooltipView__isLocked", 
    "_DifficultyTooltipView__state", 
    "_MAX_BONUSES_IN_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "lsMissionsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/tooltips/difficulty_tooltip.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.EVENT_BUS_SCOPE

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

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getCurrentQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getLastSelectedLevel

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getLevelInfo

- Kind: method
- Signature: (self, levelNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "levelNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getLevelsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getSelectedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.selectLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache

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

### last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache", 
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

### last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache", 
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

### last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache", 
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

### last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache", 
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

### last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "addArenaIDToCache", 
    "getAggregatedMissionRewards", 
    "getCompletedMissionsIndexByDifficulty", 
    "getIndexes", 
    "getMission", 
    "getMissionByIndex", 
    "getMissionIDByIndex", 
    "getMissionsCount", 
    "isArenaIDInCache", 
    "isEnabled", 
    "isProgressCompleted", 
    "missionsSorted", 
    "onDifficultyMissionsStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.addArenaIDToCache

- Kind: method
- Signature: (self, arenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getAggregatedMissionRewards

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "difficulty"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "difficulty"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getIndexes

- Kind: method
- Signature: (self, missionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getMission

- Kind: method
- Signature: (self, missionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getMissionByIndex

- Kind: method
- Signature: (self, difficulty, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "difficulty", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getMissionIDByIndex

- Kind: method
- Signature: (self, difficulty, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "difficulty", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getMissionsCount

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "difficulty"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.isArenaIDInCache

- Kind: method
- Signature: (self, arenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.isProgressCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.missionsSorted

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "difficulty"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_LastStandSquadEntity__createUnitLeaveMeta", 
    "_LastStandSquadEntity__difficultyLevelCtrl", 
    "_LastStandSquadEntity__getLeaveSquadBuilder", 
    "_LastStandSquadEntity__showBuilderDialog", 
    "_LastStandSquadEntity__showEventDisabledDialog", 
    "_LastStandSquadEntity__updateQueueTypeFromUnit", 
    "_LastStandSquadEntity__updateVehiclesWatcher", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_goToHangar", 
    "_onInventoryVehiclesUpdated", 
    "_onLevelsInfoReady", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_setDifficultyLevel", 
    "_showUnitActionNames", 
    "_updateEntityType", 
    "currentQueueType", 
    "doAction", 
    "doBattleQueue", 
    "eventsCache", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "init", 
    "leave", 
    "loadHangar", 
    "lobbyContext", 
    "lsCtrl", 
    "lsVehicleCtrl", 
    "prbEntity", 
    "setReserve", 
    "showDialog", 
    "storage", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__createUnitLeaveMeta

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unlockCtx", 
      "isSwitching"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__getLeaveSquadBuilder

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__showBuilderDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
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

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__showEventDisabledDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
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

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__updateQueueTypeFromUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__updateVehiclesWatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._onInventoryVehiclesUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._onLevelsInfoReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._onServerSettingChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._onUnitMemberVehiclesChanged

- Kind: method
- Signature: (self, accoundDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accoundDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._setDifficultyLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._updateEntityType

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.currentQueueType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.doBattleQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.loadHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.setReserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.showDialog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "meta", 
      "callback", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitExtraChanged

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extras"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitPlayerRemoved

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "playerData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playerID", 
      "prevRoleFlags", 
      "nextRoleFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitVehicleChanged

- Kind: method
- Signature: (self, dbID, vehInvID, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehInvID", 
      "vehTypeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.MS_IN_SECOND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.POP_UP_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PRE_QUEUE_ENTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PRE_QUEUE_EXIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_PreBattleQueueView__app", 
    "_PreBattleQueueView__fillCommonInfo", 
    "_PreBattleQueueView__fillSelectedDifficulty", 
    "_PreBattleQueueView__fillSelectedVehicle", 
    "_PreBattleQueueView__getSelectedDifficultyLevel", 
    "_PreBattleQueueView__onDifficultyLevelChanged", 
    "_PreBattleQueueView__onEscape", 
    "_PreBattleQueueView__onExitBattleButtonClick", 
    "_PreBattleQueueView__onMoveSpace", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_appLoader", 
    "_difficultyLevelCtrl", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_itemsCache", 
    "_loadModel", 
    "_lsMissionsCtrl", 
    "_onLoading", 
    "createToolTipContent", 
    "onUnitFlagsChanged", 
    "viewModel"
  ], 
  "bases": [
    "last_stand.gui.impl.lobby.base_view.BaseView"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__fillCommonInfo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/pre_battle_queue_view.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__fillSelectedDifficulty

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/pre_battle_queue_view.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__fillSelectedVehicle

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/pre_battle_queue_view.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__getSelectedDifficultyLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/pre_battle_queue_view.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__onDifficultyLevelChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/pre_battle_queue_view.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__onEscape

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/pre_battle_queue_view.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__onExitBattleButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/pre_battle_queue_view.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__onMoveSpace

- Kind: method
- Signature: (moveTypeArgs=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "moveTypeArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/pre_battle_queue_view.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/pre_battle_queue_view.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/pre_battle_queue_view.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/pre_battle_queue_view.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._loadModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/pre_battle_queue_view.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/pre_battle_queue_view.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/pre_battle_queue_view.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/pre_battle_queue_view.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsExitButtonAvailable", 
    "getSelectedDifficultyType", 
    "getSelectedVehicleType", 
    "getTimerStartTime", 
    "onEscape", 
    "onExitBattle", 
    "selectedDifficulty", 
    "selectedVehicle", 
    "setIsExitButtonAvailable", 
    "setTimerStartTime"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.selectable_view_model.SelectableViewModel"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/pre_battle_queue_view_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.getIsExitButtonAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/pre_battle_queue_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.getSelectedDifficultyType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/pre_battle_queue_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.getSelectedVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/pre_battle_queue_view_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.getTimerStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/pre_battle_queue_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.selectedDifficulty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.selectedVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.setIsExitButtonAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/pre_battle_queue_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.setTimerStartTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/pre_battle_queue_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.SFViewLoadParams"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.StateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT", 
    "SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.VIEW_ALIAS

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

### last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "emblem", 
    "getEmblemType", 
    "getRoleKey", 
    "setRoleKey"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.vehicle_info_model.VehicleInfoModel"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/vehicle_info_block_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel.emblem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel.getEmblemType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/vehicle_info_block_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel.getRoleKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/vehicle_info_block_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel.setRoleKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/vehicle_info_block_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view._BACKGROUND_ALPHA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.fillPrestigeEmblemModel

- Kind: function
- Signature: (model, level, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "level", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prestige/prestige_helpers.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.getFormattedMissionsList

- Kind: function
- Signature: (missionsIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "missionsIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_difficulty_missions_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.getVehiclePrestige

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.hasVehiclePrestige

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.sf_lobby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._onClose (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._onEventDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getCompletedMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getIsLocked (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getIsNew (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getMissionCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getModifier (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setCompletedMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setIsLocked (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setIsNew (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setMissionCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setModifier (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setState (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.attachCursor (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.changeSpace (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.createBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.createLobby (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.destroyBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.destroyLobby (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.detachCursor (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getApp (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getAppStateID (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getSpaceID (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.handleKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.showLobby (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.syncCursor (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.addArenaIDToCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getAggregatedMissionRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getIndexes (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getMission (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getMissionByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getMissionIDByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getMissionsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.isArenaIDInCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.missionsSorted (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__createUnitLeaveMeta (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__getLeaveSquadBuilder (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__showBuilderDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__showEventDisabledDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__updateQueueTypeFromUnit (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__updateVehiclesWatcher (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._createActionsHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._createScheduler (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._goToHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._onLevelsInfoReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._onServerSettingChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._setDifficultyLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._updateEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.doAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.doBattleQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.getQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.leave (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.loadHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.setReserve (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.showDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._showUnitActionNames (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.currentQueueType (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.prbEntity (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.getIsExitButtonAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.getSelectedDifficultyType (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.getSelectedVehicleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.getTimerStartTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.setIsExitButtonAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.setTimerStartTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.selectedDifficulty (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.selectedVehicle (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel — INHERITS → gui.impl.gen.view_models.views.selectable_view_model.SelectableViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__fillCommonInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__fillSelectedDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__fillSelectedVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__getSelectedDifficultyLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__onDifficultyLevelChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__onEscape (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__onExitBattleButtonClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__onMoveSpace (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._loadModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView.onUnitFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__app (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView — INHERITS → last_stand.gui.impl.lobby.base_view.BaseView (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.SFViewLoadParams — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.SFViewLoadParams.uiImpl (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.StateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel.getEmblemType (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel.getRoleKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel.setRoleKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel.emblem (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel — INHERITS → gui.impl.gen.view_models.common.vehicle_info_model.VehicleInfoModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewFlags — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.ViewFlags.getViewType (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.sf_lobby — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- last_stand.gui.impl.lobby.pre_battle_queue_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- last_stand.gui.impl.lobby.pre_battle_queue_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.pre_battle_queue_view — IMPORTS → time (Runtime module namespace reference)
- last_stand.gui.impl.lobby.pre_battle_queue_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:00:49Z | runtime_introspection | Read-only REPL inventory: 175 symbols and 168 relationships.
