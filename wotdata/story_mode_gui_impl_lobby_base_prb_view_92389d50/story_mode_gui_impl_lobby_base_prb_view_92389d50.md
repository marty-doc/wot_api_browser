# story_mode.gui.impl.lobby.base_prb_view runtime API

- Module: story_mode.gui.impl.lobby.base_prb_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:09Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### story_mode.gui.impl.lobby.base_prb_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BasePrbView", 
    "IAppLoader", 
    "IStoryModeController", 
    "LOGGER_NAME", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "g_prbLoader", 
    "getLogger"
  ]
}

### story_mode.gui.impl.lobby.base_prb_view.BasePrbView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LAYOUT_ID", 
    "MODEL_CLASS", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_appLoader", 
    "_quit", 
    "_storyModeCtrl"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### story_mode.gui.impl.lobby.base_prb_view.BasePrbView._quit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.BasePrbView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader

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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader", 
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

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "missionId", 
      "taskId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceStop"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.impl.lobby.base_prb_view.PREBATTLE_ACTION_NAME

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

### story_mode.gui.impl.lobby.base_prb_view.PrbAction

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

### story_mode.gui.impl.lobby.base_prb_view.ViewFlags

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

### story_mode.gui.impl.lobby.base_prb_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewFlags", 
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

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.ViewSettings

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

### story_mode.gui.impl.lobby.base_prb_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewSettings", 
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

### story_mode.gui.impl.lobby.base_prb_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewSettings"
}

### story_mode.gui.impl.lobby.base_prb_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewSettings"
}

### story_mode.gui.impl.lobby.base_prb_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewSettings"
}

### story_mode.gui.impl.lobby.base_prb_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewSettings"
}

### story_mode.gui.impl.lobby.base_prb_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewSettings"
}

### story_mode.gui.impl.lobby.base_prb_view._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### story_mode.gui.impl.lobby.base_prb_view.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.base_prb_view.getLogger

- Kind: function
- Signature: (name=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1574, 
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

- story_mode.gui.impl.lobby.base_prb_view.BasePrbView — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.BasePrbView._quit (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.BasePrbView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.attachCursor (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.changeSpace (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.createBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.createLobby (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.destroyBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.destroyLobby (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.detachCursor (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.fini (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getApp (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getAppStateID (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getSpaceID (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.handleKey (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.init (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.showLobby (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IAppLoader.syncCursor (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.ViewFlags — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.ViewFlags.getViewType (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.ViewImpl._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.ViewImpl._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createContextMenu (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createPopOver (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createToolTip (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.ViewSettings — DECLARES_METHOD → story_mode.gui.impl.lobby.base_prb_view.ViewSettings.clear (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.base_prb_view.ViewSettings.flags (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.base_prb_view.ViewSettings.layoutID (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.base_prb_view.ViewSettings.model (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.base_prb_view.ViewSettings.proxy (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.base_prb_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.impl.lobby.base_prb_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:09Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 94 relationships.
