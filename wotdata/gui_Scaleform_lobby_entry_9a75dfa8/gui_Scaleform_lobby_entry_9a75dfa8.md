# gui.Scaleform.lobby_entry runtime API

- Module: gui.Scaleform.lobby_entry
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:42:59Z
- Symbols: 428
- Resources: 0

## Runtime symbols

### gui.Scaleform.lobby_entry

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "ADVANCED_COMPLEX_TOOLTIPS", 
    "AppEntry", 
    "BaseStateObserver", 
    "BigWorld", 
    "CacheManager", 
    "ColorSchemeManager", 
    "ContainerManager", 
    "ContextMenuManager", 
    "CursorManager", 
    "DefaultContainer", 
    "EVENT_BUS_SCOPE", 
    "EventLogManager", 
    "GUICommonEvent", 
    "GameInputMgr", 
    "GlobalVarsManager", 
    "GraphicsOptimizationManager", 
    "GuiGlobalSpaceID", 
    "IGuiLoader", 
    "ImageManager", 
    "LOBBY_REQUIRED_LIBRARIES", 
    "LoaderManager", 
    "LobbyEntry", 
    "LobbyStateMachine", 
    "LobbyVoiceChatManager", 
    "NavigationEvent", 
    "PopUpContainer", 
    "PopoverManager", 
    "R", 
    "SCALEFORM_SWF_PATH_V3", 
    "SFViewLoadParams", 
    "ScaleformTutorialManager", 
    "ScopeTemplates", 
    "ShowingStatus", 
    "SoundManager", 
    "SubhangarObserver", 
    "ToolTip", 
    "TweenManager", 
    "UILoggerManager", 
    "UntrackedState", 
    "UtilsManager", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "WindowLayer", 
    "_UntrackedStateForwardedParams", 
    "_UntrackedStateObserver", 
    "_logger", 
    "absolute_import", 
    "collectLobbyTooltipsBuilders", 
    "dependency", 
    "g_eventBus", 
    "g_playerEvents", 
    "getLobbyStateMachine", 
    "getLogger", 
    "namedtuple", 
    "typing", 
    "uniprof"
  ]
}

### gui.Scaleform.lobby_entry.AppEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 90, 
  "attribute_names": [
    "_AppEntry__onAppResolutionChanged", 
    "_AppEntry__onMainWindowStatusChanged", 
    "_AppEntry__onScreenResolutionChanged", 
    "_addGameCallbacks", 
    "_createCacheManager", 
    "_createColorSchemeManager", 
    "_createContainerManager", 
    "_createContextMenuManager", 
    "_createCursorManager", 
    "_createEventLogMgr", 
    "_createGameInputManager", 
    "_createGlobalVarsManager", 
    "_createGraphicsOptimizationManager", 
    "_createImageManager", 
    "_createLoaderManager", 
    "_createManagers", 
    "_createPopoverManager", 
    "_createSoundManager", 
    "_createToolTipManager", 
    "_createTutorialManager", 
    "_createTweenManager", 
    "_createUILoggerManager", 
    "_createUtilsManager", 
    "_createVoiceChatManager", 
    "_getRequiredLibraries", 
    "_loadWaiting", 
    "_removeGameCallbacks", 
    "_setup", 
    "active", 
    "afterCreate", 
    "appNS", 
    "attachCursor", 
    "beforeDelete", 
    "blurBackgroundViews", 
    "cacheManager", 
    "colorManager", 
    "containerManager", 
    "contextMenuManager", 
    "ctrlModeFlags", 
    "cursorMgr", 
    "detachCursor", 
    "eventLogMgr", 
    "fireEventAfterInitialization", 
    "gameInputManager", 
    "getBackgroundAlpha", 
    "getToolTipMgr", 
    "graphicsOptimizationManager", 
    "guiLoader", 
    "imageManager", 
    "initialized", 
    "isModalViewShown", 
    "loadView", 
    "loaderManager", 
    "onAsInitializationCompleted", 
    "popoverManager", 
    "printObjectsReport", 
    "setBackgroundAlpha", 
    "setCacheMgr", 
    "setColorSchemeMgr", 
    "setContainerMgr", 
    "setContextMenuMgr", 
    "setCursorMgr", 
    "setEventLogMgr", 
    "setGameInputMgr", 
    "setGlobalVarsMgr", 
    "setGraphicsOptimizationManager", 
    "setImageManager", 
    "setLoaderMgr", 
    "setMouseEventsEnabled", 
    "setPopoverMgr", 
    "setSoundMgr", 
    "setTextMgr", 
    "setTooltipMgr", 
    "setTutorialMgr", 
    "setTweenMgr", 
    "setUILoggerMgr", 
    "setUtilsMgr", 
    "setVoiceChatMgr", 
    "settingsCore", 
    "soundManager", 
    "syncCursor", 
    "tutorialManager", 
    "unblurBackgroundViews", 
    "updateScale", 
    "updateStage", 
    "updateTooltip", 
    "utilsManager", 
    "varsManager", 
    "voiceChatManager", 
    "waitingManager"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
    "gui.Scaleform.framework.entities.abstract.ApplicationMeta.ApplicationMeta"
  ]
}

### gui.Scaleform.lobby_entry.AppEntry._AppEntry__onAppResolutionChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._AppEntry__onMainWindowStatusChanged

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._AppEntry__onScreenResolutionChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._addGameCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createCacheManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createColorSchemeManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createContainerManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 578, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createContextMenuManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createCursorManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createEventLogMgr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createGameInputManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createGlobalVarsManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createGraphicsOptimizationManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createImageManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createLoaderManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createManagers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createPopoverManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createToolTipManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createTutorialManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createTweenManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createUILoggerManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createUtilsManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._createVoiceChatManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._getRequiredLibraries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._loadWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._removeGameCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry._setup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.active

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.afterCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.appNS

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "3"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.beforeDelete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.blurBackgroundViews

- Kind: method
- Signature: (self, ownLayer, blurAnimRepeatCount, blurRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ownLayer", 
      "blurAnimRepeatCount", 
      "blurRadius"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.cacheManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.colorManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.containerManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.contextMenuManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.ctrlModeFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.cursorMgr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.detachCursor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.eventLogMgr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.fireEventAfterInitialization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.gameInputManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.getBackgroundAlpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.getToolTipMgr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.graphicsOptimizationManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.imageManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.initialized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.isModalViewShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.loadView

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadParams"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.lobby_entry.AppEntry.loaderManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.onAsInitializationCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.popoverManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.printObjectsReport

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gc", 
      "flags", 
      "movieName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "16655", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setBackgroundAlpha

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "notSilentChange"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setCacheMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setColorSchemeMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setContainerMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setContextMenuMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setCursorMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setEventLogMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setGameInputMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setGlobalVarsMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setGraphicsOptimizationManager

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setImageManager

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setLoaderMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setMouseEventsEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setPopoverMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setSoundMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setTextMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setTooltipMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setTutorialMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setTweenMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setUILoggerMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setUtilsMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.setVoiceChatMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "3"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.tutorialManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.unblurBackgroundViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.updateScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.updateStage

- Kind: method
- Signature: (self, w, h, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "w", 
      "h", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.updateTooltip

- Kind: method
- Signature: (self, tooltipData, linkage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tooltipData", 
      "linkage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/application.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.AppEntry.utilsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.varsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.voiceChatManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.waitingManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.BaseStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.lobby_entry.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.BaseStateObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.BaseStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.BaseStateObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.CacheManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.CacheManagerMeta.CacheManagerMeta"
  ]
}

### gui.Scaleform.lobby_entry.CacheManager.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.CacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/CacheManager.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ColorSchemeManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ColorSchemeManager__onAccountSettingsChange", 
    "_dispose", 
    "_makeAdjustTuple", 
    "_makeRGB", 
    "_packRGB", 
    "_populate", 
    "getColorGroup", 
    "getColorScheme", 
    "getIsColorBlind", 
    "getRGBA", 
    "settingsCore", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ColorSchemeManagerMeta.ColorSchemeManagerMeta"
  ]
}

### gui.Scaleform.lobby_entry.ColorSchemeManager._ColorSchemeManager__onAccountSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ColorSchemeManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ColorSchemeManager._makeAdjustTuple

- Kind: method
- Signature: (cls, subScheme)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subScheme"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ColorSchemeManager._makeRGB

- Kind: method
- Signature: (cls, subScheme)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subScheme"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ColorSchemeManager._packRGB

- Kind: method
- Signature: (cls, rgba)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "rgba"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ColorSchemeManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ColorSchemeManager.getColorGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ColorSchemeManager.getColorScheme

- Kind: method
- Signature: (self, schemeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schemeName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ColorSchemeManager.getIsColorBlind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ColorSchemeManager.getRGBA

- Kind: method
- Signature: (self, schemeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schemeName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ColorSchemeManager.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ContainerManager__addLoadingView", 
    "_ContainerManager__addViewToCache", 
    "_ContainerManager__onViewLoadInit", 
    "_ContainerManager__onViewLoaded", 
    "_ContainerManager__showAndInitializeView", 
    "_dispose", 
    "clear", 
    "closePopUps", 
    "destroyViews", 
    "getContainer", 
    "getView", 
    "getViewByKey", 
    "getVisibleLayers", 
    "hideContainers", 
    "isContainerShown", 
    "isModalViewsIsExists", 
    "isViewAvailable", 
    "isViewCreated", 
    "isViewInCache", 
    "load", 
    "loadChain", 
    "registerViewContainer", 
    "setVisibleLayers", 
    "showContainers", 
    "unregisterViewContainer"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ContainerManagerMeta.ContainerManagerMeta", 
    "gui.Scaleform.framework.managers.containers.IContainerManager"
  ]
}

### gui.Scaleform.lobby_entry.ContainerManager._ContainerManager__addLoadingView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager._ContainerManager__addViewToCache

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager._ContainerManager__onViewLoadInit

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1354, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.lobby_entry.ContainerManager._ContainerManager__onViewLoaded

- Kind: method
- Signature: (self, pyView, loadParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pyView", 
      "loadParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager._ContainerManager__showAndInitializeView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.closePopUps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.destroyViews

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "name"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.getView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.getViewByKey

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.getVisibleLayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.hideContainers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layers", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.isContainerShown

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.isModalViewsIsExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.isViewAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.isViewCreated

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.isViewInCache

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.load

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadParams"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.loadChain

- Kind: method
- Signature: (self, chainItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chainItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.registerViewContainer

- Kind: method
- Signature: (self, layer, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "uniqueName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.setVisibleLayers

- Kind: method
- Signature: (self, layerList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layerList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.showContainers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layers", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContainerManager.unregisterViewContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContainerManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 1250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContextMenuManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ContextMenuManager__disposeHandler", 
    "_ContextMenuManager__isMenuActive", 
    "_ContextMenuManager__onKeyDown", 
    "_dispose", 
    "_onOptionsChanged", 
    "_sendOptionsToFlash", 
    "getCurrentHandler", 
    "onHide", 
    "onOptionSelect", 
    "pyHide", 
    "requestOptions", 
    "show"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ContextMenuManagerMeta.ContextMenuManagerMeta"
  ]
}

### gui.Scaleform.lobby_entry.ContextMenuManager._ContextMenuManager__disposeHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContextMenuManager._ContextMenuManager__isMenuActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContextMenuManager._ContextMenuManager__onKeyDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContextMenuManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContextMenuManager._onOptionsChanged

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "options"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContextMenuManager._sendOptionsToFlash

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "options"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContextMenuManager.getCurrentHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContextMenuManager.onHide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContextMenuManager.onOptionSelect

- Kind: method
- Signature: (self, optionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContextMenuManager.pyHide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContextMenuManager.requestOptions

- Kind: method
- Signature: (self, handlerType, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "handlerType", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ContextMenuManager.show

- Kind: method
- Signature: (self, menuType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "menuType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.CursorManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ARROW", 
    "AUTO", 
    "BUTTON", 
    "DRAG_CLOSE", 
    "DRAG_OPEN", 
    "HAND", 
    "IBEAM", 
    "MOVE", 
    "RESIZE", 
    "ROTATE", 
    "_CursorManager__DAAPI_ERROR", 
    "_CursorManager__restoreDeviceMousePosition", 
    "_CursorManager__saveDeviceMousePosition", 
    "_CursorManager__setSFMousePosition", 
    "_populate", 
    "attachCursor", 
    "detachCursor", 
    "hide", 
    "resetMousePosition", 
    "setCursorForced", 
    "show", 
    "syncCursor"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.CursorManagerMeta.CursorManagerMeta"
  ]
}

### gui.Scaleform.lobby_entry.CursorManager._CursorManager__restoreDeviceMousePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.CursorManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/cursor_mgr.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.CursorManager._CursorManager__saveDeviceMousePosition

- Kind: method
- Signature: (self, mouseLeft, mouseTop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.CursorManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mouseLeft", 
      "mouseTop"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/cursor_mgr.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.CursorManager._CursorManager__setSFMousePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.CursorManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/cursor_mgr.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.CursorManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.CursorManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/cursor_mgr.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.CursorManager.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.CursorManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "3"
    ], 
    "filename": "scripts/client/gui/Scaleform/managers/cursor_mgr.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.CursorManager.detachCursor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.CursorManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/cursor_mgr.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.CursorManager.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.CursorManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/cursor_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.CursorManager.resetMousePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.CursorManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/cursor_mgr.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.CursorManager.setCursorForced

- Kind: method
- Signature: (self, cursor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.CursorManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cursor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/cursor_mgr.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.CursorManager.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.CursorManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/cursor_mgr.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.CursorManager.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.CursorManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "3"
    ], 
    "filename": "scripts/client/gui/Scaleform/managers/cursor_mgr.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.DefaultContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_onViewCreated", 
    "_setMainView"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.SingleViewContainer"
  ]
}

### gui.Scaleform.lobby_entry.DefaultContainer._onViewCreated

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.DefaultContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.DefaultContainer._setMainView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.DefaultContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.EVENT_BUS_SCOPE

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

### gui.Scaleform.lobby_entry.EventLogManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_EventLogManager__addPackageToSendList", 
    "_EventLogManager__encodeEvent", 
    "_EventLogManager__sendPackageToServer", 
    "_EventLogManager__sendSavedPackageToServer", 
    "_populate", 
    "destroy", 
    "logEvent"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.EventLogManagerMeta.EventLogManagerMeta"
  ]
}

### gui.Scaleform.lobby_entry.EventLogManager._EventLogManager__addPackageToSendList

- Kind: method
- Signature: (self, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.EventLogManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "package"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/event_logging.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.EventLogManager._EventLogManager__encodeEvent

- Kind: method
- Signature: (self, subSystemType, eventType, uiid, arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.EventLogManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "subSystemType", 
      "eventType", 
      "uiid", 
      "arg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/event_logging.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.EventLogManager._EventLogManager__sendPackageToServer

- Kind: method
- Signature: (self, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.EventLogManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "package"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/event_logging.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.EventLogManager._EventLogManager__sendSavedPackageToServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.EventLogManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/event_logging.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.EventLogManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.EventLogManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/event_logging.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.EventLogManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.EventLogManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/event_logging.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.EventLogManager.logEvent

- Kind: method
- Signature: (self, subSystemType, eventType, uiid, arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.EventLogManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "subSystemType", 
      "eventType", 
      "uiid", 
      "arg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/event_logging.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GUICommonEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LOBBY_VIEW_LOADED", 
    "LOBBY_VIEW_LOADING"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.lobby_entry.GameInputMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_clearChatKeyHandlers", 
    "_dispose", 
    "_getCurrentChatKey", 
    "_populate", 
    "_setupChatKeyHandlers", 
    "addEscapeListener", 
    "bwProto", 
    "handleGlobalKeyEvent", 
    "removeEscapeListener", 
    "updateChatKeyHandlers"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.GameInputManagerMeta.GameInputManagerMeta"
  ]
}

### gui.Scaleform.lobby_entry.GameInputMgr._clearChatKeyHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GameInputMgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GameInputMgr._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GameInputMgr.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GameInputMgr._getCurrentChatKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GameInputMgr.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GameInputMgr._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GameInputMgr.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GameInputMgr._setupChatKeyHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GameInputMgr.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GameInputMgr.addEscapeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GameInputMgr.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GameInputMgr.handleGlobalKeyEvent

- Kind: method
- Signature: (self, keyCode, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "keyCode", 
      "eventType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GameInputMgr.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GameInputMgr.removeEscapeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GameInputMgr.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GameInputMgr.updateChatKeyHandlers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/managers/GameInputMgr.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_GlobalVarsManager__tutorialLoader", 
    "_isLoginLoadInfoRequested", 
    "getLocaleOverride", 
    "isAsia", 
    "isChina", 
    "isDevelopment", 
    "isFreeXpToTankman", 
    "isInRoaming", 
    "isKorea", 
    "isLoginLoadedAtFirstTime", 
    "isPersonalMissionsEnabled", 
    "isRentalsEnabled", 
    "isRoamingEnabled", 
    "isShowLangaugeBar", 
    "isShowLoginRssFeed", 
    "isShowServerStats", 
    "isTradeInEnabled", 
    "isTutorialRunning", 
    "isVehicleRestoreEnabled", 
    "isWalletAvailable", 
    "itemsCache", 
    "lobbyContext", 
    "tradeIn", 
    "wallet"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta"
  ]
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.getLocaleOverride

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isAsia

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isChina

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isDevelopment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isFreeXpToTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isInRoaming

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isKorea

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isLoginLoadedAtFirstTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isPersonalMissionsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isRentalsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isRoamingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isShowLangaugeBar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isShowLoginRssFeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isShowServerStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isTradeInEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isTutorialRunning

- Kind: method
- Signature: (self, tutorialID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tutorialID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isVehicleRestoreEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GlobalVarsManager.isWalletAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/GlobalVarsManager.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_GraphicsOptimizationManager__handleGuiVisibility", 
    "_GraphicsOptimizationManager__onSettingsChanged", 
    "_GraphicsOptimizationManager__optimizationController", 
    "_dispose", 
    "_populate", 
    "getEnable", 
    "isOptimizationAvailable", 
    "isOptimizationEnabled", 
    "registerOptimizationArea", 
    "switchOptimizationEnabled", 
    "unregisterOptimizationArea", 
    "updateOptimizationArea"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.GraphicsOptimizationManagerMeta.GraphicsOptimizationManagerMeta"
  ]
}

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager._GraphicsOptimizationManager__handleGuiVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/optimization_manager.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager._GraphicsOptimizationManager__onSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/optimization_manager.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/optimization_manager.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/optimization_manager.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager.getEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/optimization_manager.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager.isOptimizationAvailable

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/optimization_manager.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager.isOptimizationEnabled

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/optimization_manager.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager.registerOptimizationArea

- Kind: method
- Signature: (self, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/optimization_manager.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager.switchOptimizationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/optimization_manager.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager.unregisterOptimizationArea

- Kind: method
- Signature: (self, optimizationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optimizationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/optimization_manager.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager.updateOptimizationArea

- Kind: method
- Signature: (self, optimizationID, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "optimizationID", 
      "x", 
      "y", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/optimization_manager.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.GuiGlobalSpaceID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.lobby_entry.IGuiLoader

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

### gui.Scaleform.lobby_entry.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.IGuiLoader"
}

### gui.Scaleform.lobby_entry.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.IGuiLoader", 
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

### gui.Scaleform.lobby_entry.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.IGuiLoader"
}

### gui.Scaleform.lobby_entry.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.IGuiLoader", 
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

### gui.Scaleform.lobby_entry.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.IGuiLoader"
}

### gui.Scaleform.lobby_entry.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.IGuiLoader"
}

### gui.Scaleform.lobby_entry.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.IGuiLoader"
}

### gui.Scaleform.lobby_entry.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.IGuiLoader"
}

### gui.Scaleform.lobby_entry.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.IGuiLoader"
}

### gui.Scaleform.lobby_entry.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.IGuiLoader"
}

### gui.Scaleform.lobby_entry.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.IGuiLoader"
}

### gui.Scaleform.lobby_entry.ImageManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_dispose", 
    "_populate", 
    "loadImages", 
    "unloadImages"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ImageManagerMeta.ImageManagerMeta"
  ]
}

### gui.Scaleform.lobby_entry.ImageManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ImageManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/ImageManager.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ImageManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ImageManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/ImageManager.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ImageManager.loadImages

- Kind: method
- Signature: (self, sourceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ImageManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sourceData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/ImageManager.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ImageManager.unloadImages

- Kind: method
- Signature: (self, sourceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ImageManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sourceData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/ImageManager.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LoaderManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_LoaderManager__doLoadGuiImplView", 
    "_LoaderManager__doLoadSFView", 
    "_LoaderManager__guiLoader", 
    "_LoaderManager__handleViewDispose", 
    "_LoaderManager__handleViewLoaded", 
    "_LoaderManager__onWulfViewLoadError", 
    "_LoaderManager__onWulfViewLoaded", 
    "_LoaderManager__tutorialLoader", 
    "_dispose", 
    "cancelLoading", 
    "getViewLoadingItem", 
    "isModalViewLoading", 
    "isViewLoading", 
    "loadView", 
    "viewInitializationError", 
    "viewLoadCanceled", 
    "viewLoadError", 
    "viewLoaded"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta"
  ]
}

### gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__doLoadGuiImplView

- Kind: method
- Signature: (self, loadParams, fadeParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "loadParams", 
      "fadeParams"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 578, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__doLoadSFView

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadParams"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__handleViewDispose

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__handleViewLoaded

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__onWulfViewLoadError

- Kind: method
- Signature: (self, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__onWulfViewLoaded

- Kind: method
- Signature: (self, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LoaderManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LoaderManager.cancelLoading

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LoaderManager.getViewLoadingItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LoaderManager.isModalViewLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LoaderManager.isViewLoading

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LoaderManager.loadView

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadParams"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.lobby_entry.LoaderManager.viewInitializationError

- Kind: method
- Signature: (self, alias, viewName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "viewName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LoaderManager.viewLoadCanceled

- Kind: method
- Signature: (self, alias, viewName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "viewName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LoaderManager.viewLoadError

- Kind: method
- Signature: (self, alias, viewName, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "alias", 
      "viewName", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LoaderManager.viewLoaded

- Kind: method
- Signature: (self, alias, viewName, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "alias", 
      "viewName", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/loaders.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_LobbyEntry__finiLSM", 
    "_LobbyEntry__getWaitingFromContainer", 
    "_LobbyEntry__initLSM", 
    "_createCacheManager", 
    "_createColorSchemeManager", 
    "_createContainerManager", 
    "_createContextMenuManager", 
    "_createCursorManager", 
    "_createEventLogMgr", 
    "_createGameInputManager", 
    "_createGlobalVarsManager", 
    "_createGraphicsOptimizationManager", 
    "_createImageManager", 
    "_createLoaderManager", 
    "_createPopoverManager", 
    "_createSoundManager", 
    "_createToolTipManager", 
    "_createTutorialManager", 
    "_createTweenManager", 
    "_createUILoggerManager", 
    "_createUtilsManager", 
    "_createVoiceChatManager", 
    "_getRequiredLibraries", 
    "_loadWaiting", 
    "_setup", 
    "afterCreate", 
    "beforeDelete", 
    "loadView", 
    "stateMachine", 
    "waitingManager"
  ], 
  "bases": [
    "gui.Scaleform.framework.application.AppEntry"
  ]
}

### gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__finiLSM

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__getWaitingFromContainer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__initLSM

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createCacheManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createColorSchemeManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createContainerManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createContextMenuManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createCursorManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createEventLogMgr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createGameInputManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createGlobalVarsManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createGraphicsOptimizationManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createImageManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createLoaderManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createPopoverManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createToolTipManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createTutorialManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createTweenManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createUILoggerManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createUtilsManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._createVoiceChatManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._getRequiredLibraries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._loadWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry._setup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry.afterCreate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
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

### gui.Scaleform.lobby_entry.LobbyEntry.beforeDelete

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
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

### gui.Scaleform.lobby_entry.LobbyEntry.loadView

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadParams"
    ], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.lobby_entry.LobbyEntry.stateMachine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

### gui.Scaleform.lobby_entry.LobbyEntry.waitingManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

### gui.Scaleform.lobby_entry.LobbyStateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_LobbyStateMachine__findPreviousVisibleState", 
    "_LobbyStateMachine__findRelevantTransition", 
    "_LobbyStateMachine__getBackNavigationTargetAndParams", 
    "_LobbyStateMachine__sortNavigationQueue", 
    "_LobbyStateMachine__updateVisibleRoute", 
    "_Node__counter", 
    "_getListeners", 
    "_process", 
    "addHistoryRemovableStateSelector", 
    "addNavigationTransitionFromParent", 
    "addState", 
    "addStateConfigurator", 
    "addTransitionConfigurator", 
    "backNavigationDescription", 
    "configure", 
    "findOwningSubtree", 
    "getEmptyStateInSubtreeOf", 
    "getNonEmptyEnteredStates", 
    "getRelatedView", 
    "getStateByCls", 
    "getStateByID", 
    "getStateByViewKey", 
    "getStateFromView", 
    "getUntrackedStateFor", 
    "post", 
    "removeSubtreePrefix", 
    "start", 
    "stop", 
    "visibleRouteInfo", 
    "visibleState"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__findRelevantTransition

- Kind: method
- Signature: (self, transitions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "transitions"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentVisibleState", 
      "peekOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine._process

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitions", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.addHistoryRemovableStateSelector

- Kind: method
- Signature: (self, selector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.addNavigationTransitionFromParent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "transitionType", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "TransitionType.INTERNAL", 
      "False"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.addState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.addStateConfigurator

- Kind: method
- Signature: (self, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.addTransitionConfigurator

- Kind: method
- Signature: (self, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.backNavigationDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.findOwningSubtree

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.getEmptyStateInSubtreeOf

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.getNonEmptyEnteredStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "predicate", 
      "onlyLeaves", 
      "withNavigationDescription"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.getRelatedView

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.getStateByCls

- Kind: method
- Signature: (self, cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.getStateByID

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.getStateByViewKey

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81951, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.getStateFromView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.getUntrackedStateFor

- Kind: method
- Signature: (self, scope, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "scope", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.removeSubtreePrefix

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doValidate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.visibleRouteInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.visibleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

### gui.Scaleform.lobby_entry.LobbyVoiceChatManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_onViewAdded", 
    "_showChatInitErrorMessage", 
    "_showChatInitSuccessMessage"
  ], 
  "bases": [
    "gui.Scaleform.managers.voice_chat.BaseVoiceChatManager"
  ]
}

### gui.Scaleform.lobby_entry.LobbyVoiceChatManager._onViewAdded

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyVoiceChatManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/voice_chat.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyVoiceChatManager._showChatInitErrorMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyVoiceChatManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/voice_chat.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.LobbyVoiceChatManager._showChatInitSuccessMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyVoiceChatManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/voice_chat.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.NavigationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent", 
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

### gui.Scaleform.lobby_entry.PopUpContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.ViewContainer"
  ]
}

### gui.Scaleform.lobby_entry.PopoverManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_PopoverManager__handlerDestroyPopover", 
    "destroy", 
    "requestHidePopover", 
    "requestShowPopover"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.PopoverManagerMeta.PopoverManagerMeta"
  ]
}

### gui.Scaleform.lobby_entry.PopoverManager._PopoverManager__handlerDestroyPopover

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.PopoverManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/PopoverManager.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.PopoverManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.PopoverManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/PopoverManager.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.PopoverManager.requestHidePopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.PopoverManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/PopoverManager.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.PopoverManager.requestShowPopover

- Kind: method
- Signature: (self, alias, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.PopoverManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/PopoverManager.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.SCALEFORM_SWF_PATH_V3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.lobby_entry.SFViewLoadParams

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

### gui.Scaleform.lobby_entry.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.SFViewLoadParams"
}

### gui.Scaleform.lobby_entry.ScaleformTutorialManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_dispose", 
    "onComponentDisposed", 
    "onComponentFound", 
    "onEffectCompleted", 
    "onTriggerActivated"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.TutorialManagerMeta.TutorialManagerMeta"
  ]
}

### gui.Scaleform.lobby_entry.ScaleformTutorialManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ScaleformTutorialManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/TutorialManager.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ScaleformTutorialManager.onComponentDisposed

- Kind: method
- Signature: (self, componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ScaleformTutorialManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/TutorialManager.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ScaleformTutorialManager.onComponentFound

- Kind: method
- Signature: (self, componentId, viewTutorialId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ScaleformTutorialManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentId", 
      "viewTutorialId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/TutorialManager.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ScaleformTutorialManager.onEffectCompleted

- Kind: method
- Signature: (self, componentId, effectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ScaleformTutorialManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentId", 
      "effectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/TutorialManager.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ScaleformTutorialManager.onTriggerActivated

- Kind: method
- Signature: (self, componentId, triggerId, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ScaleformTutorialManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "componentId", 
      "triggerId", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/TutorialManager.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ShowingStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HIDDEN", 
    "HIDING", 
    "SHOWING", 
    "SHOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.lobby_entry.SoundManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_populate", 
    "playControlSound", 
    "playEffectSound", 
    "soundEventHandler"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.SoundManagerMeta.SoundManagerMeta"
  ]
}

### gui.Scaleform.lobby_entry.SoundManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.SoundManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/SoundManager.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.SoundManager.playControlSound

- Kind: method
- Signature: (self, state, eventType, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.SoundManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "eventType", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/SoundManager.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.SoundManager.playEffectSound

- Kind: method
- Signature: (self, effectName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.SoundManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/SoundManager.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.SoundManager.soundEventHandler

- Kind: method
- Signature: (self, soundsTypeSection, state, eventType, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.SoundManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "soundsTypeSection", 
      "state", 
      "eventType", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/SoundManager.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.SubhangarObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SubhangarObserver__configureSubHangars", 
    "_SubhangarObserver__hangarSpace", 
    "_SubhangarObserver__navigationsFinished", 
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.Scaleform.lobby_entry.SubhangarObserver._SubhangarObserver__configureSubHangars

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.SubhangarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.SubhangarObserver._SubhangarObserver__navigationsFinished

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.SubhangarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.SubhangarObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.SubhangarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.SubhangarObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.SubhangarObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.SubhangarObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.SubhangarObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.SubhangarObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.SubhangarObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_ToolTip__cacheTooltipData", 
    "_ToolTip__destroyTooltipWindow", 
    "_ToolTip__onAccountBecomeNonPlayer", 
    "_ToolTip__onAppCreating", 
    "_ToolTip__onGUISpaceEntered", 
    "_dispose", 
    "_onWulfWindowStatusChanged", 
    "_populate", 
    "appLoader", 
    "getTypedTooltipDefaultBuildArgs", 
    "gui", 
    "handleKeyEvent", 
    "hide", 
    "isReadyToHandleKey", 
    "isSupportAdvanced", 
    "onCreateComplexTooltip", 
    "onCreateTypedTooltip", 
    "onCreateWulfTooltip", 
    "onHideTooltip", 
    "show", 
    "tooltipWindow"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ToolTipMgrMeta.ToolTipMgrMeta"
  ]
}

### gui.Scaleform.lobby_entry.ToolTip._ToolTip__cacheTooltipData

- Kind: method
- Signature: (self, tooltipType, tooltipID, args, stateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "tooltipType", 
      "tooltipID", 
      "args", 
      "stateType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip._ToolTip__destroyTooltipWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip._ToolTip__onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip._ToolTip__onAppCreating

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip._ToolTip__onGUISpaceEntered

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip._onWulfWindowStatusChanged

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip.getTypedTooltipDefaultBuildArgs

- Kind: method
- Signature: (self, tooltipType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltipType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip.isReadyToHandleKey

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip.isSupportAdvanced

- Kind: method
- Signature: (self, tooltipType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltipType"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip.onCreateComplexTooltip

- Kind: method
- Signature: (self, tooltipId, stateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tooltipId", 
      "stateType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip.onCreateTypedTooltip

- Kind: method
- Signature: (self, tooltipType, args, stateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tooltipType", 
      "args", 
      "stateType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip.onCreateWulfTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "tooltipType", 
      "args", 
      "x", 
      "y", 
      "parent", 
      "ownerViewID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip.onHideTooltip

- Kind: method
- Signature: (self, tooltipId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltipId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip.show

- Kind: method
- Signature: (self, data, linkage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "linkage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/tooltip_mgr.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.ToolTip.tooltipWindow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.ToolTip"
}

### gui.Scaleform.lobby_entry.TweenManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "THRESHOLD_VALUE_IN_CURRENT_FRAME", 
    "_TweenManager__checkRequiredValues", 
    "_TweenManager__clearPlayStackElement", 
    "_TweenManager__loadTweenConstraintsXML", 
    "_TweenManager__onTweenStarted", 
    "_TweenManager__updatePosition", 
    "_dispose", 
    "_populate", 
    "checkAnimProps", 
    "createTween", 
    "disposeAll", 
    "disposeTween", 
    "isTweenInStack", 
    "pauseAllTween", 
    "playAllTween", 
    "resetAllTweens"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.TweenManagerMeta.TweenManagerMeta"
  ]
}

### gui.Scaleform.lobby_entry.TweenManager._TweenManager__checkRequiredValues

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/TweenSystem.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.TweenManager._TweenManager__clearPlayStackElement

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "element"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/TweenSystem.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.TweenManager._TweenManager__loadTweenConstraintsXML

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/TweenSystem.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.TweenManager._TweenManager__onTweenStarted

- Kind: method
- Signature: (self, tween)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tween"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/TweenSystem.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.TweenManager._TweenManager__updatePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/TweenSystem.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.TweenManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/TweenSystem.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.TweenManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/TweenSystem.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.TweenManager.checkAnimProps

- Kind: method
- Signature: (self, startData, deltaData, ratio)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "startData", 
      "deltaData", 
      "ratio"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/TweenSystem.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.TweenManager.createTween

- Kind: method
- Signature: (self, tween)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tween"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/TweenSystem.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.TweenManager.disposeAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/TweenSystem.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.TweenManager.disposeTween

- Kind: method
- Signature: (self, tweenOnDispose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tweenOnDispose"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/TweenSystem.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.TweenManager.isTweenInStack

- Kind: method
- Signature: (self, tween)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tween"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/TweenSystem.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.TweenManager.pauseAllTween

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/TweenSystem.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.TweenManager.playAllTween

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/TweenSystem.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.TweenManager.resetAllTweens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/TweenSystem.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UILoggerManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_logger", 
    "onLog"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.UILoggerManagerMeta.UILoggerManagerMeta"
  ]
}

### gui.Scaleform.lobby_entry.UILoggerManager.onLog

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UILoggerManager", 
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

### gui.Scaleform.lobby_entry.UntrackedState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LOAD_PARAMS_KEY", 
    "_onEntered", 
    "_onExited", 
    "getParamsExitedWith", 
    "getViewKey", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.lobby_entry.UntrackedState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UntrackedState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UntrackedState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UntrackedState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UntrackedState.getParamsExitedWith

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UntrackedState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UntrackedState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UntrackedState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UntrackedState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UntrackedState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_UtilsManager__isKeyboardKey", 
    "_UtilsManager__unregisterMrgs", 
    "_dispose", 
    "changeStringCasing", 
    "destroy", 
    "getAbsoluteUrl", 
    "getCharFromVirtualKey", 
    "getFirstDayOfWeek", 
    "getGUINations", 
    "getHtmlIconText", 
    "getMonthsNames", 
    "getNationIndices", 
    "getNationNames", 
    "getWeekDayNames", 
    "intToStringWithPrefixPatern", 
    "isTwelveHoursFormat", 
    "mapScaleformToVirtualKey", 
    "registerTextManager", 
    "textManager"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta"
  ]
}

### gui.Scaleform.lobby_entry.UtilsManager._UtilsManager__isKeyboardKey

- Kind: method
- Signature: (self, inKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager._UtilsManager__unregisterMrgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager.changeStringCasing

- Kind: method
- Signature: (self, string, isUpper, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "string", 
      "isUpper", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager.getAbsoluteUrl

- Kind: method
- Signature: (cls, relativeUrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "relativeUrl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager.getCharFromVirtualKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager.getFirstDayOfWeek

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager.getGUINations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager.getHtmlIconText

- Kind: method
- Signature: (cls, properties)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "properties"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager.getMonthsNames

- Kind: method
- Signature: (self, full, isUpper, isLower)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "full", 
      "isUpper", 
      "isLower"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager.getNationIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager.getNationNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager.getWeekDayNames

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "full", 
      "isUpper", 
      "isLower", 
      "useRegionSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager.intToStringWithPrefixPatern

- Kind: method
- Signature: (self, value, count, fill)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "value", 
      "count", 
      "fill"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager.isTwelveHoursFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager.mapScaleformToVirtualKey

- Kind: method
- Signature: (self, inKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager.registerTextManager

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/UtilsManager.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.UtilsManager.textManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

### gui.Scaleform.lobby_entry.VIEW_ALIAS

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

### gui.Scaleform.lobby_entry.ViewFlags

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

### gui.Scaleform.lobby_entry.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry.ViewFlags", 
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

### gui.Scaleform.lobby_entry.WindowLayer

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

### gui.Scaleform.lobby_entry._UntrackedStateForwardedParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_UntrackedStateForwardedParams(loadParams, args, kwargs)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "kwargs", 
    "loadParams"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.lobby_entry._UntrackedStateForwardedParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry._UntrackedStateForwardedParams", 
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

### gui.Scaleform.lobby_entry._UntrackedStateForwardedParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _UntrackedStateForwardedParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry._UntrackedStateForwardedParams", 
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

### gui.Scaleform.lobby_entry._UntrackedStateForwardedParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _UntrackedStateForwardedParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry._UntrackedStateForwardedParams", 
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

### gui.Scaleform.lobby_entry._UntrackedStateForwardedParams.args

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry._UntrackedStateForwardedParams"
}

### gui.Scaleform.lobby_entry._UntrackedStateForwardedParams.kwargs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry._UntrackedStateForwardedParams"
}

### gui.Scaleform.lobby_entry._UntrackedStateForwardedParams.loadParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry._UntrackedStateForwardedParams"
}

### gui.Scaleform.lobby_entry._UntrackedStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.Scaleform.lobby_entry._UntrackedStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry._UntrackedStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry._UntrackedStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.lobby_entry._UntrackedStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry._logger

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

### gui.Scaleform.lobby_entry.collectLobbyTooltipsBuilders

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
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.lobby_entry.g_playerEvents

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

### gui.Scaleform.lobby_entry.getLobbyStateMachine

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

### gui.Scaleform.lobby_entry.getLogger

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

### gui.Scaleform.lobby_entry.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._AppEntry__onAppResolutionChanged (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._AppEntry__onMainWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._AppEntry__onScreenResolutionChanged (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._addGameCallbacks (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createCacheManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createColorSchemeManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createContainerManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createContextMenuManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createCursorManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createEventLogMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createGameInputManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createGlobalVarsManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createImageManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createLoaderManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createManagers (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createPopoverManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createSoundManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createToolTipManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createTutorialManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createTweenManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createUILoggerManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createUtilsManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._createVoiceChatManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._getRequiredLibraries (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._loadWaiting (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._removeGameCallbacks (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry._setup (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.active (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.afterCreate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.attachCursor (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.beforeDelete (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.blurBackgroundViews (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.detachCursor (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.fireEventAfterInitialization (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.getBackgroundAlpha (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.getToolTipMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.isModalViewShown (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.loadView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.onAsInitializationCompleted (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.printObjectsReport (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setBackgroundAlpha (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setCacheMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setColorSchemeMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setContainerMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setContextMenuMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setCursorMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setEventLogMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setGameInputMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setGlobalVarsMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setImageManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setLoaderMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setMouseEventsEnabled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setPopoverMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setSoundMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setTextMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setTooltipMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setTutorialMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setTweenMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setUILoggerMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setUtilsMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.setVoiceChatMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.syncCursor (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.unblurBackgroundViews (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.updateScale (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.updateStage (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.AppEntry.updateTooltip (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.appNS (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.cacheManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.colorManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.containerManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.contextMenuManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.ctrlModeFlags (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.cursorMgr (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.eventLogMgr (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.gameInputManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.graphicsOptimizationManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.imageManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.initialized (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.loaderManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.popoverManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.soundManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.tutorialManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.utilsManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.varsManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.voiceChatManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.AppEntry.waitingManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry — INHERITS → gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.Scaleform.lobby_entry.AppEntry — INHERITS → gui.Scaleform.framework.entities.abstract.ApplicationMeta.ApplicationMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.BaseStateObserver — DECLARES_METHOD → gui.Scaleform.lobby_entry.BaseStateObserver.clear (Runtime class dictionary)
- gui.Scaleform.lobby_entry.BaseStateObserver — DECLARES_METHOD → gui.Scaleform.lobby_entry.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.Scaleform.lobby_entry.BaseStateObserver — DECLARES_METHOD → gui.Scaleform.lobby_entry.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.Scaleform.lobby_entry.BaseStateObserver — DECLARES_METHOD → gui.Scaleform.lobby_entry.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.Scaleform.lobby_entry.BaseStateObserver — DECLARES_METHOD → gui.Scaleform.lobby_entry.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.Scaleform.lobby_entry.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.lobby_entry.CacheManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.CacheManager.getSettings (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CacheManager — INHERITS → gui.Scaleform.framework.entities.abstract.CacheManagerMeta.CacheManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ColorSchemeManager._ColorSchemeManager__onAccountSettingsChange (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ColorSchemeManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ColorSchemeManager._makeAdjustTuple (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ColorSchemeManager._makeRGB (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ColorSchemeManager._packRGB (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ColorSchemeManager._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ColorSchemeManager.getColorGroup (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ColorSchemeManager.getColorScheme (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ColorSchemeManager.getIsColorBlind (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ColorSchemeManager.getRGBA (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ColorSchemeManager.update (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager — INHERITS → gui.Scaleform.framework.entities.abstract.ColorSchemeManagerMeta.ColorSchemeManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager._ContainerManager__addLoadingView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager._ContainerManager__addViewToCache (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager._ContainerManager__onViewLoadInit (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager._ContainerManager__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager._ContainerManager__showAndInitializeView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.clear (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.closePopUps (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.destroyViews (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.getContainer (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.getView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.getViewByKey (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.getVisibleLayers (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.hideContainers (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.isContainerShown (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.isModalViewsIsExists (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.isViewAvailable (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.isViewCreated (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.isViewInCache (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.load (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.loadChain (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.registerViewContainer (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.setVisibleLayers (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.showContainers (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContainerManager.unregisterViewContainer (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager — INHERITS → gui.Scaleform.framework.entities.abstract.ContainerManagerMeta.ContainerManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ContainerManager — INHERITS → gui.Scaleform.framework.managers.containers.IContainerManager (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContextMenuManager._ContextMenuManager__disposeHandler (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContextMenuManager._ContextMenuManager__isMenuActive (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContextMenuManager._ContextMenuManager__onKeyDown (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContextMenuManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContextMenuManager._onOptionsChanged (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContextMenuManager._sendOptionsToFlash (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContextMenuManager.getCurrentHandler (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContextMenuManager.onHide (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContextMenuManager.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContextMenuManager.pyHide (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContextMenuManager.requestOptions (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ContextMenuManager.show (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager — INHERITS → gui.Scaleform.framework.entities.abstract.ContextMenuManagerMeta.ContextMenuManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.CursorManager._CursorManager__restoreDeviceMousePosition (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.CursorManager._CursorManager__saveDeviceMousePosition (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.CursorManager._CursorManager__setSFMousePosition (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.CursorManager._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.CursorManager.attachCursor (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.CursorManager.detachCursor (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.CursorManager.hide (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.CursorManager.resetMousePosition (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.CursorManager.setCursorForced (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.CursorManager.show (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.CursorManager.syncCursor (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager — INHERITS → gui.Scaleform.framework.entities.abstract.CursorManagerMeta.CursorManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.DefaultContainer — DECLARES_METHOD → gui.Scaleform.lobby_entry.DefaultContainer._onViewCreated (Runtime class dictionary)
- gui.Scaleform.lobby_entry.DefaultContainer — DECLARES_METHOD → gui.Scaleform.lobby_entry.DefaultContainer._setMainView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.DefaultContainer — INHERITS → gui.Scaleform.framework.managers.containers.SingleViewContainer (Runtime class __bases__)
- gui.Scaleform.lobby_entry.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.lobby_entry.EventLogManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.EventLogManager._EventLogManager__addPackageToSendList (Runtime class dictionary)
- gui.Scaleform.lobby_entry.EventLogManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.EventLogManager._EventLogManager__encodeEvent (Runtime class dictionary)
- gui.Scaleform.lobby_entry.EventLogManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.EventLogManager._EventLogManager__sendPackageToServer (Runtime class dictionary)
- gui.Scaleform.lobby_entry.EventLogManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.EventLogManager._EventLogManager__sendSavedPackageToServer (Runtime class dictionary)
- gui.Scaleform.lobby_entry.EventLogManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.EventLogManager._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.EventLogManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.EventLogManager.destroy (Runtime class dictionary)
- gui.Scaleform.lobby_entry.EventLogManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.EventLogManager.logEvent (Runtime class dictionary)
- gui.Scaleform.lobby_entry.EventLogManager — INHERITS → gui.Scaleform.framework.entities.abstract.EventLogManagerMeta.EventLogManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.GUICommonEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.lobby_entry.GameInputMgr — DECLARES_METHOD → gui.Scaleform.lobby_entry.GameInputMgr._clearChatKeyHandlers (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr — DECLARES_METHOD → gui.Scaleform.lobby_entry.GameInputMgr._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr — DECLARES_METHOD → gui.Scaleform.lobby_entry.GameInputMgr._getCurrentChatKey (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr — DECLARES_METHOD → gui.Scaleform.lobby_entry.GameInputMgr._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr — DECLARES_METHOD → gui.Scaleform.lobby_entry.GameInputMgr._setupChatKeyHandlers (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr — DECLARES_METHOD → gui.Scaleform.lobby_entry.GameInputMgr.addEscapeListener (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr — DECLARES_METHOD → gui.Scaleform.lobby_entry.GameInputMgr.handleGlobalKeyEvent (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr — DECLARES_METHOD → gui.Scaleform.lobby_entry.GameInputMgr.removeEscapeListener (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr — DECLARES_METHOD → gui.Scaleform.lobby_entry.GameInputMgr.updateChatKeyHandlers (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr — INHERITS → gui.Scaleform.framework.entities.abstract.GameInputManagerMeta.GameInputManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.getLocaleOverride (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isAsia (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isChina (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isDevelopment (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isFreeXpToTankman (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isInRoaming (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isKorea (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isLoginLoadedAtFirstTime (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isPersonalMissionsEnabled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isRentalsEnabled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isRoamingEnabled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isShowLangaugeBar (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isShowLoginRssFeed (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isShowServerStats (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isTradeInEnabled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isTutorialRunning (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isVehicleRestoreEnabled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GlobalVarsManager.isWalletAvailable (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager — INHERITS → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GraphicsOptimizationManager._GraphicsOptimizationManager__handleGuiVisibility (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GraphicsOptimizationManager._GraphicsOptimizationManager__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GraphicsOptimizationManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GraphicsOptimizationManager._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GraphicsOptimizationManager.getEnable (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GraphicsOptimizationManager.isOptimizationAvailable (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GraphicsOptimizationManager.isOptimizationEnabled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GraphicsOptimizationManager.registerOptimizationArea (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GraphicsOptimizationManager.switchOptimizationEnabled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GraphicsOptimizationManager.unregisterOptimizationArea (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.GraphicsOptimizationManager.updateOptimizationArea (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager — INHERITS → gui.Scaleform.framework.entities.abstract.GraphicsOptimizationManagerMeta.GraphicsOptimizationManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.GuiGlobalSpaceID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.lobby_entry.IGuiLoader — DECLARES_METHOD → gui.Scaleform.lobby_entry.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.lobby_entry.IGuiLoader — DECLARES_METHOD → gui.Scaleform.lobby_entry.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.lobby_entry.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ImageManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ImageManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ImageManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ImageManager._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ImageManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ImageManager.loadImages (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ImageManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ImageManager.unloadImages (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ImageManager — INHERITS → gui.Scaleform.framework.entities.abstract.ImageManagerMeta.ImageManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__doLoadGuiImplView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__doLoadSFView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__handleViewDispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__handleViewLoaded (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__onWulfViewLoadError (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__onWulfViewLoaded (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LoaderManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LoaderManager.cancelLoading (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LoaderManager.getViewLoadingItem (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LoaderManager.isModalViewLoading (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LoaderManager.isViewLoading (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LoaderManager.loadView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LoaderManager.viewInitializationError (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LoaderManager.viewLoadCanceled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LoaderManager.viewLoadError (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LoaderManager.viewLoaded (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager — INHERITS → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__finiLSM (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__getWaitingFromContainer (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__initLSM (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createCacheManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createColorSchemeManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createContainerManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createContextMenuManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createCursorManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createEventLogMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createGameInputManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createGlobalVarsManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createImageManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createLoaderManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createPopoverManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createSoundManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createToolTipManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createTutorialManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createTweenManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createUILoggerManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createUtilsManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._createVoiceChatManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._getRequiredLibraries (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._loadWaiting (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry._setup (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry.afterCreate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry.beforeDelete (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyEntry.loadView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.LobbyEntry.stateMachine (Runtime property descriptor)
- gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.LobbyEntry.waitingManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.LobbyEntry — INHERITS → gui.Scaleform.framework.application.AppEntry (Runtime class __bases__)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__findRelevantTransition (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine._getListeners (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine._process (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.addHistoryRemovableStateSelector (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.addNavigationTransitionFromParent (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.addState (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.addStateConfigurator (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.addTransitionConfigurator (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.configure (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.findOwningSubtree (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.getEmptyStateInSubtreeOf (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.getNonEmptyEnteredStates (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.getRelatedView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.getStateByCls (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.getStateByID (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.getStateByViewKey (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.getStateFromView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.getUntrackedStateFor (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.post (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.removeSubtreePrefix (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.start (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyStateMachine.stop (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.LobbyStateMachine.backNavigationDescription (Runtime property descriptor)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.LobbyStateMachine.visibleRouteInfo (Runtime property descriptor)
- gui.Scaleform.lobby_entry.LobbyStateMachine — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.LobbyStateMachine.visibleState (Runtime property descriptor)
- gui.Scaleform.lobby_entry.LobbyStateMachine — INHERITS → frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gui.Scaleform.lobby_entry.LobbyStateMachine — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.lobby_entry.LobbyVoiceChatManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyVoiceChatManager._onViewAdded (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyVoiceChatManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyVoiceChatManager._showChatInitErrorMessage (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyVoiceChatManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.LobbyVoiceChatManager._showChatInitSuccessMessage (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyVoiceChatManager — INHERITS → gui.Scaleform.managers.voice_chat.BaseVoiceChatManager (Runtime class __bases__)
- gui.Scaleform.lobby_entry.NavigationEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.Scaleform.lobby_entry.NavigationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.lobby_entry.PopUpContainer — INHERITS → gui.Scaleform.framework.managers.containers.ViewContainer (Runtime class __bases__)
- gui.Scaleform.lobby_entry.PopoverManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.PopoverManager._PopoverManager__handlerDestroyPopover (Runtime class dictionary)
- gui.Scaleform.lobby_entry.PopoverManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.PopoverManager.destroy (Runtime class dictionary)
- gui.Scaleform.lobby_entry.PopoverManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.PopoverManager.requestHidePopover (Runtime class dictionary)
- gui.Scaleform.lobby_entry.PopoverManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.PopoverManager.requestShowPopover (Runtime class dictionary)
- gui.Scaleform.lobby_entry.PopoverManager — INHERITS → gui.Scaleform.framework.entities.abstract.PopoverManagerMeta.PopoverManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.SFViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.lobby_entry.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ScaleformTutorialManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ScaleformTutorialManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ScaleformTutorialManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ScaleformTutorialManager.onComponentDisposed (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ScaleformTutorialManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ScaleformTutorialManager.onComponentFound (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ScaleformTutorialManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ScaleformTutorialManager.onEffectCompleted (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ScaleformTutorialManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.ScaleformTutorialManager.onTriggerActivated (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ScaleformTutorialManager — INHERITS → gui.Scaleform.framework.entities.abstract.TutorialManagerMeta.TutorialManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ShowingStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.lobby_entry.SoundManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.SoundManager._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SoundManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.SoundManager.playControlSound (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SoundManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.SoundManager.playEffectSound (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SoundManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.SoundManager.soundEventHandler (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SoundManager — INHERITS → gui.Scaleform.framework.entities.abstract.SoundManagerMeta.SoundManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.SubhangarObserver — DECLARES_METHOD → gui.Scaleform.lobby_entry.SubhangarObserver._SubhangarObserver__configureSubHangars (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SubhangarObserver — DECLARES_METHOD → gui.Scaleform.lobby_entry.SubhangarObserver._SubhangarObserver__navigationsFinished (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SubhangarObserver — DECLARES_METHOD → gui.Scaleform.lobby_entry.SubhangarObserver.clear (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SubhangarObserver — DECLARES_METHOD → gui.Scaleform.lobby_entry.SubhangarObserver.isObservingState (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SubhangarObserver — DECLARES_METHOD → gui.Scaleform.lobby_entry.SubhangarObserver.onEnterState (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SubhangarObserver — DECLARES_METHOD → gui.Scaleform.lobby_entry.SubhangarObserver.onExitState (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SubhangarObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip._ToolTip__cacheTooltipData (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip._ToolTip__destroyTooltipWindow (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip._ToolTip__onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip._ToolTip__onAppCreating (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip._ToolTip__onGUISpaceEntered (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip._onWulfWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip.getTypedTooltipDefaultBuildArgs (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip.handleKeyEvent (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip.hide (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip.isReadyToHandleKey (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip.isSupportAdvanced (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip.onCreateComplexTooltip (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip.onCreateTypedTooltip (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip.onCreateWulfTooltip (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip.onHideTooltip (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.lobby_entry.ToolTip.show (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.ToolTip.tooltipWindow (Runtime property descriptor)
- gui.Scaleform.lobby_entry.ToolTip — INHERITS → gui.Scaleform.framework.entities.abstract.ToolTipMgrMeta.ToolTipMgrMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.TweenManager._TweenManager__checkRequiredValues (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.TweenManager._TweenManager__clearPlayStackElement (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.TweenManager._TweenManager__loadTweenConstraintsXML (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.TweenManager._TweenManager__onTweenStarted (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.TweenManager._TweenManager__updatePosition (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.TweenManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.TweenManager._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.TweenManager.checkAnimProps (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.TweenManager.createTween (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.TweenManager.disposeAll (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.TweenManager.disposeTween (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.TweenManager.isTweenInStack (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.TweenManager.pauseAllTween (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.TweenManager.playAllTween (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.TweenManager.resetAllTweens (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager — INHERITS → gui.Scaleform.framework.entities.abstract.TweenManagerMeta.TweenManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.UILoggerManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UILoggerManager.onLog (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UILoggerManager — INHERITS → gui.Scaleform.framework.entities.abstract.UILoggerManagerMeta.UILoggerManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.UntrackedState — DECLARES_METHOD → gui.Scaleform.lobby_entry.UntrackedState._onEntered (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UntrackedState — DECLARES_METHOD → gui.Scaleform.lobby_entry.UntrackedState._onExited (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UntrackedState — DECLARES_METHOD → gui.Scaleform.lobby_entry.UntrackedState.getParamsExitedWith (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UntrackedState — DECLARES_METHOD → gui.Scaleform.lobby_entry.UntrackedState.getViewKey (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UntrackedState — DECLARES_METHOD → gui.Scaleform.lobby_entry.UntrackedState.serializeParams (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UntrackedState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager._UtilsManager__isKeyboardKey (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager._UtilsManager__unregisterMrgs (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager.changeStringCasing (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager.destroy (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager.getAbsoluteUrl (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager.getCharFromVirtualKey (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager.getFirstDayOfWeek (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager.getGUINations (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager.getHtmlIconText (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager.getMonthsNames (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager.getNationIndices (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager.getNationNames (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager.getWeekDayNames (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager.intToStringWithPrefixPatern (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager.isTwelveHoursFormat (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager.mapScaleformToVirtualKey (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.lobby_entry.UtilsManager.registerTextManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager — DECLARES_PROPERTY → gui.Scaleform.lobby_entry.UtilsManager.textManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.UtilsManager — INHERITS → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ViewFlags — DECLARES_METHOD → gui.Scaleform.lobby_entry.ViewFlags.getViewType (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.lobby_entry.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.lobby_entry._UntrackedStateForwardedParams — DECLARES_METHOD → gui.Scaleform.lobby_entry._UntrackedStateForwardedParams._asdict (Runtime class dictionary)
- gui.Scaleform.lobby_entry._UntrackedStateForwardedParams — DECLARES_METHOD → gui.Scaleform.lobby_entry._UntrackedStateForwardedParams._make (Runtime class dictionary)
- gui.Scaleform.lobby_entry._UntrackedStateForwardedParams — DECLARES_METHOD → gui.Scaleform.lobby_entry._UntrackedStateForwardedParams._replace (Runtime class dictionary)
- gui.Scaleform.lobby_entry._UntrackedStateForwardedParams — DECLARES_PROPERTY → gui.Scaleform.lobby_entry._UntrackedStateForwardedParams.args (Runtime property descriptor)
- gui.Scaleform.lobby_entry._UntrackedStateForwardedParams — DECLARES_PROPERTY → gui.Scaleform.lobby_entry._UntrackedStateForwardedParams.kwargs (Runtime property descriptor)
- gui.Scaleform.lobby_entry._UntrackedStateForwardedParams — DECLARES_PROPERTY → gui.Scaleform.lobby_entry._UntrackedStateForwardedParams.loadParams (Runtime property descriptor)
- gui.Scaleform.lobby_entry._UntrackedStateForwardedParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.lobby_entry._UntrackedStateObserver — DECLARES_METHOD → gui.Scaleform.lobby_entry._UntrackedStateObserver.isObservingState (Runtime class dictionary)
- gui.Scaleform.lobby_entry._UntrackedStateObserver — DECLARES_METHOD → gui.Scaleform.lobby_entry._UntrackedStateObserver.onEnterState (Runtime class dictionary)
- gui.Scaleform.lobby_entry._UntrackedStateObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.Scaleform.lobby_entry — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.lobby_entry — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.lobby_entry — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.lobby_entry — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.lobby_entry — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.lobby_entry — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- gui.Scaleform.lobby_entry — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:42:59Z | runtime_introspection | Read-only REPL inventory: 428 symbols and 431 relationships.
