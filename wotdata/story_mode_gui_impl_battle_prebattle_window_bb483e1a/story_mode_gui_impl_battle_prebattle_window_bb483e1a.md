# story_mode.gui.impl.battle.prebattle_window runtime API

- Module: story_mode.gui.impl.battle.prebattle_window
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:04Z
- Symbols: 182
- Resources: 0

## Runtime symbols

### story_mode.gui.impl.battle.prebattle_window

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "BaseWaitQueueView", 
    "BattleReplay", 
    "BigWorld", 
    "DestroyWindowOnDisconnectMixin", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "IAppLoader", 
    "IArenaLoadController", 
    "IBattleSessionProvider", 
    "IGuiLoader", 
    "IStoryModeController", 
    "LOGGER_NAME", 
    "LogButtons", 
    "LogWindows", 
    "MissionWindowLogger", 
    "PrebattleView", 
    "PrebattleWindow", 
    "PrebattleWindowViewModel", 
    "R", 
    "SoundGroups", 
    "UseStoryModeFading", 
    "VIEW_ALIAS", 
    "ViewSettings", 
    "WWISE", 
    "WindowFlags", 
    "WindowImpl", 
    "_hideCursor", 
    "_logger", 
    "absolute_import", 
    "app_getter", 
    "avatar_getter", 
    "dependency", 
    "getLogger", 
    "getLoreSettings", 
    "getOpenedPrebattleView", 
    "loading", 
    "partial", 
    "sendViewLoadedEvent", 
    "showQueueWindow", 
    "typing"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView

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
    "_onArenaCreated", 
    "_onLoading", 
    "_onWaitQueueTimeout", 
    "_stopTimer", 
    "_timerCallback", 
    "startWaitQueue", 
    "storyModeCtrl"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/base_queue_view.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._onArenaCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/base_queue_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/base_queue_view.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._onWaitQueueTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/base_queue_view.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._stopTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/base_queue_view.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView.startWaitQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/base_queue_view.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_DestroyWindowOnDisconnectMixin__disconnectHandler", 
    "_finalize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin._DestroyWindowOnDisconnectMixin__disconnectHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/mixins.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/mixins.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.GAMEMODE_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.impl.battle.prebattle_window.GAMEMODE_STATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.impl.battle.prebattle_window.IAppLoader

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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader", 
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

### story_mode.gui.impl.battle.prebattle_window.IArenaLoadController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.spaceLoadStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.updateSpaceLoadProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IArenaLoadController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController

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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController", 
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

### story_mode.gui.impl.battle.prebattle_window.LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.impl.battle.prebattle_window.LogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ABOUT", 
    "APPLY", 
    "BATTLE", 
    "CLOSE", 
    "CONTINUE", 
    "GARAGE", 
    "HELP", 
    "INFO", 
    "OK", 
    "QUIT", 
    "RESTART_BATTLE", 
    "SELECT", 
    "SETTINGS", 
    "SKIP", 
    "SUBMIT", 
    "TAB", 
    "TAB_SECTION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.LogWindows

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "COMPLETED_TASKS_WARNING", 
    "CONGRATULATIONS", 
    "ENTRY_POINT", 
    "ENTRY_POINT_EVENT", 
    "ENTRY_POINT_TOOLTIP", 
    "ENTRY_POINT_TOOLTIP_EVENT", 
    "EPILOGUE", 
    "ESCAPE_MENU", 
    "EVENT_WELCOME", 
    "HELP", 
    "INFO_PAGE", 
    "INTRO_VIDEO", 
    "MISSION_SELECTION", 
    "MODE_SELECTOR_CARD", 
    "NEWBIE_ADVERTISING", 
    "OUTRO_VIDEO", 
    "POST_BATTLE", 
    "PRE_BATTLE", 
    "QUEUE", 
    "SETTINGS_MENU", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.MissionWindowLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "logOpen"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.WindowLogger"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.MissionWindowLogger.logOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.MissionWindowLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_gotoBattleHandler", 
    "_missionLoreSettings", 
    "_onLoaded", 
    "_onLoading", 
    "_onWaitQueueTimeout", 
    "_sessionProvider", 
    "_storyModeCtrl", 
    "_uiLogger", 
    "app", 
    "arenaLoadCompleted", 
    "missionId", 
    "restart", 
    "spaceLoadCompleted", 
    "viewModel"
  ], 
  "bases": [
    "story_mode.gui.impl.base_queue_view.BaseWaitQueueView", 
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/battle/prebattle_window.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/battle/prebattle_window.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView._gotoBattleHandler

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView", 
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

### story_mode.gui.impl.battle.prebattle_window.PrebattleView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/battle/prebattle_window.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/battle/prebattle_window.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView._onWaitQueueTimeout

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView", 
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

### story_mode.gui.impl.battle.prebattle_window.PrebattleView.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView"
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView.arenaLoadCompleted

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView", 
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

### story_mode.gui.impl.battle.prebattle_window.PrebattleView.restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/battle/prebattle_window.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/battle/prebattle_window.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView"
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.impl.mixins.DestroyWindowOnDisconnectMixin", 
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsLoading", 
    "getMissionNumber", 
    "onGotoBattle", 
    "onLoaded", 
    "setIsLoading", 
    "setMissionNumber"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/battle/prebattle_window_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel.getIsLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/battle/prebattle_window_view_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel.getMissionNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/battle/prebattle_window_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel.setIsLoading

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/battle/prebattle_window_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel.setMissionNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/battle/prebattle_window_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.UseStoryModeFading

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_fadeManager"
  ], 
  "bases": [
    "gui.impl.common.fade_manager.UseFading"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.VIEW_ALIAS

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

### story_mode.gui.impl.battle.prebattle_window.ViewSettings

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

### story_mode.gui.impl.battle.prebattle_window.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.ViewSettings", 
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

### story_mode.gui.impl.battle.prebattle_window.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.ViewSettings"
}

### story_mode.gui.impl.battle.prebattle_window.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.ViewSettings"
}

### story_mode.gui.impl.battle.prebattle_window.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.ViewSettings"
}

### story_mode.gui.impl.battle.prebattle_window.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.ViewSettings"
}

### story_mode.gui.impl.battle.prebattle_window.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.ViewSettings"
}

### story_mode.gui.impl.battle.prebattle_window.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl"
}

### story_mode.gui.impl.battle.prebattle_window.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl"
}

### story_mode.gui.impl.battle.prebattle_window._hideCursor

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
    "filename": "story_mode/scripts/client/story_mode/gui/impl/battle/prebattle_window.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window._logger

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

### story_mode.gui.impl.battle.prebattle_window.app_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "appLoader"
  ], 
  "bases": [
    "__builtin__.property"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.getLogger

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

### story_mode.gui.impl.battle.prebattle_window.getLoreSettings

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
    "filename": "story_mode/scripts/client/story_mode/gui/impl/battle/lore_settings_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.getOpenedPrebattleView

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
    "filename": "story_mode/scripts/client/story_mode/gui/impl/battle/prebattle_window.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.sendViewLoadedEvent

- Kind: function
- Signature: (layoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "layoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.prebattle_window.showQueueWindow

- Kind: function
- Signature: (isSkipButtonVisible=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isSkipButtonVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 129, 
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

- story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._finalize (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._onArenaCreated (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._onLoading (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._onWaitQueueTimeout (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._stopTimer (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView.startWaitQueue (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin._DestroyWindowOnDisconnectMixin__disconnectHandler (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin._finalize (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.attachCursor (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.changeSpace (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.createBattle (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.createLobby (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.destroyBattle (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.destroyLobby (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.detachCursor (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.fini (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.getApp (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.getAppStateID (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.getDefBattleApp (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.getSpaceID (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.getWaitingWorker (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.handleKey (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.init (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.showLobby (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.switchAccountEntity (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IAppLoader.syncCursor (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.IArenaLoadController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IArenaLoadController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IArenaLoadController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IArenaLoadController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IArenaLoadController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IArenaLoadController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.exit (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.getCtx (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.start (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.stop (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.battleCache (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.dynamic (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.invitations (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.shared (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IGuiLoader.fini (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IGuiLoader.init (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IGuiLoader.entitiesFactory (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IGuiLoader.formatters (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IGuiLoader.layoutManager (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IGuiLoader.resourceManager (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IGuiLoader.scale (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IGuiLoader.systemLocale (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IGuiLoader.tutorial (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IGuiLoader.uiLogger (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IGuiLoader.windowsManager (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.LogButtons — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.LogButtons — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.LogWindows — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.LogWindows — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.MissionWindowLogger — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.MissionWindowLogger.logOpen (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.MissionWindowLogger — INHERITS → story_mode.uilogging.story_mode.loggers.WindowLogger (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.PrebattleView._finalize (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.PrebattleView._getEvents (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.PrebattleView._gotoBattleHandler (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.PrebattleView._onLoaded (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.PrebattleView._onLoading (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.PrebattleView._onWaitQueueTimeout (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.PrebattleView.arenaLoadCompleted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.PrebattleView.restart (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.PrebattleView.spaceLoadCompleted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.PrebattleView.app (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.PrebattleView.viewModel (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView — INHERITS → story_mode.gui.impl.base_queue_view.BaseWaitQueueView (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel._initialize (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel.getIsLoading (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel.getMissionNumber (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel.setIsLoading (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel.setMissionNumber (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.PrebattleWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.PrebattleWindow — INHERITS → story_mode.gui.impl.mixins.DestroyWindowOnDisconnectMixin (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.UseStoryModeFading — INHERITS → gui.impl.common.fade_manager.UseFading (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.ViewSettings — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.ViewSettings.clear (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.ViewSettings.flags (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.ViewSettings.layoutID (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.ViewSettings.model (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.ViewSettings.proxy (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.ViewSettings.sharedLayoutID (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.WindowImpl._onClosed (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.WindowImpl._onDecoratorReady (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.WindowImpl._onMinimize (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.WindowImpl.cascade (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.WindowImpl.center (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl — DECLARES_METHOD → story_mode.gui.impl.battle.prebattle_window.WindowImpl.move (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.WindowImpl.area (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl — DECLARES_PROPERTY → story_mode.gui.impl.battle.prebattle_window.WindowImpl.windowModel (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.app_getter — INHERITS → __builtin__.property (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.impl.battle.prebattle_window — IMPORTS → BattleReplay (Runtime module namespace reference)
- story_mode.gui.impl.battle.prebattle_window — IMPORTS → BigWorld (Runtime module namespace reference)
- story_mode.gui.impl.battle.prebattle_window — IMPORTS → SoundGroups (Runtime module namespace reference)
- story_mode.gui.impl.battle.prebattle_window — IMPORTS → WWISE (Runtime module namespace reference)
- story_mode.gui.impl.battle.prebattle_window — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- story_mode.gui.impl.battle.prebattle_window — IMPORTS → gui.game_loading.loading (Runtime module namespace reference)
- story_mode.gui.impl.battle.prebattle_window — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.gui.impl.battle.prebattle_window — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:04Z | runtime_introspection | Read-only REPL inventory: 182 symbols and 184 relationships.
