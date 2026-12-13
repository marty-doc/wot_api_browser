# gui.Scaleform.framework.application runtime API

- Module: gui.Scaleform.framework.application
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:13Z
- Symbols: 203
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.application

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AppEntry", 
    "AppLifeCycleEvent", 
    "ApplicationMeta", 
    "DAAPIRootBridge", 
    "EVENT_BUS_SCOPE", 
    "FlashComponentWrapper", 
    "GUI_CTRL_MODE_FLAG", 
    "GameEvent", 
    "IGuiLoader", 
    "ISettingsCore", 
    "LoadViewEvent", 
    "MainView", 
    "MainWindow", 
    "ViewEventsListener", 
    "WindowStatus", 
    "_WULF_COMPONENT_CLASS", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_guiResetters", 
    "g_repeatKeyHandlers", 
    "logging", 
    "settings_constants", 
    "weakref"
  ]
}

### gui.Scaleform.framework.application.AppEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 93, 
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

### gui.Scaleform.framework.application.AppEntry._AppEntry__onAppResolutionChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._AppEntry__onMainWindowStatusChanged

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._AppEntry__onScreenResolutionChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._addGameCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createCacheManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createColorSchemeManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createContainerManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createContextMenuManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createCursorManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createEventLogMgr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createGameInputManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createGlobalVarsManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createGraphicsOptimizationManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createImageManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createLoaderManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createManagers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createPopoverManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createToolTipManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createTutorialManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createTweenManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createUILoggerManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createUtilsManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._createVoiceChatManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._getRequiredLibraries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._loadWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._removeGameCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._setup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.active

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.afterCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.appNS

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.beforeDelete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.blurBackgroundViews

- Kind: method
- Signature: (self, ownLayer, blurAnimRepeatCount, blurRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.cacheManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.colorManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.containerManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.contextMenuManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.ctrlModeFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.cursorMgr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.detachCursor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.eventLogMgr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.fireEventAfterInitialization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.gameInputManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.getBackgroundAlpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.getToolTipMgr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.graphicsOptimizationManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.imageManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.initialized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.isModalViewShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.loadView

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.loaderManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.onAsInitializationCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.popoverManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.printObjectsReport

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setBackgroundAlpha

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setCacheMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setColorSchemeMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setContainerMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setContextMenuMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setCursorMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setEventLogMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setGameInputMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setGlobalVarsMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setGraphicsOptimizationManager

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setImageManager

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setLoaderMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setMouseEventsEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setPopoverMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setSoundMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setTextMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setTooltipMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setTutorialMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setTweenMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setUILoggerMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setUtilsMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.setVoiceChatMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.tutorialManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.unblurBackgroundViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.updateScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.updateStage

- Kind: method
- Signature: (self, w, h, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.updateTooltip

- Kind: method
- Signature: (self, tooltipData, linkage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.utilsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.varsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.voiceChatManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.waitingManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppLifeCycleEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATING", 
    "DESTROYED", 
    "INITIALIZED", 
    "INITIALIZING", 
    "ns"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.framework.application.AppLifeCycleEvent.ns

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppLifeCycleEvent"
}

### gui.Scaleform.framework.application.ApplicationMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "as_blurBackgroundViewsS", 
    "as_disposeS", 
    "as_isDAAPIInitedS", 
    "as_loadLibrariesS", 
    "as_populateS", 
    "as_registerManagersS", 
    "as_setMouseEventsEnabledS", 
    "as_unblurBackgroundViewsS", 
    "as_updateStageS", 
    "handleGlobalKeyEvent", 
    "onAsInitializationCompleted", 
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
    "setPopoverMgr", 
    "setSoundMgr", 
    "setTextMgr", 
    "setTooltipMgr", 
    "setTutorialMgr", 
    "setTweenMgr", 
    "setUILoggerMgr", 
    "setUtilsMgr", 
    "setVoiceChatMgr"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.application.ApplicationMeta.as_blurBackgroundViewsS

- Kind: method
- Signature: (self, ownLayer, blurAnimRepeatCount, blurRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.as_disposeS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.as_isDAAPIInitedS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.as_loadLibrariesS

- Kind: method
- Signature: (self, list)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.as_populateS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.as_registerManagersS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.as_setMouseEventsEnabledS

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.as_unblurBackgroundViewsS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.as_updateStageS

- Kind: method
- Signature: (self, w, h, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.handleGlobalKeyEvent

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.onAsInitializationCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setCacheMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setColorSchemeMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setContainerMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setContextMenuMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setCursorMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setEventLogMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setGameInputMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setGlobalVarsMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setGraphicsOptimizationManager

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setImageManager

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setLoaderMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setPopoverMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setSoundMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setTextMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setTooltipMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setTutorialMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setTweenMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setUILoggerMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setUtilsMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.setVoiceChatMgr

- Kind: method
- Signature: (self, mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.DAAPIRootBridge

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_DAAPIRootBridge__initCallback", 
    "_DAAPIRootBridge__isInited", 
    "_DAAPIRootBridge__pyScript", 
    "_DAAPIRootBridge__rootPath", 
    "_onSWFInited", 
    "clear", 
    "setPyScript"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.application.DAAPIRootBridge._onSWFInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.DAAPIRootBridge"
}

### gui.Scaleform.framework.application.DAAPIRootBridge.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.DAAPIRootBridge"
}

### gui.Scaleform.framework.application.DAAPIRootBridge.setPyScript

- Kind: method
- Signature: (self, pyScript)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.DAAPIRootBridge"
}

### gui.Scaleform.framework.application.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.Scaleform.framework.application.FlashComponentWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_FlashComponentWrapper__doActivate", 
    "active", 
    "addExternalCallback", 
    "addExternalCallbacks", 
    "afterCreate", 
    "beforeDelete", 
    "close", 
    "component", 
    "createComponent", 
    "getMember", 
    "handleExternalInterfaceCallback", 
    "isActive", 
    "isVisible", 
    "movie", 
    "moviePath", 
    "movieUid", 
    "removeAllCallbacks", 
    "removeExternalCallback", 
    "removeExternalCallbacks", 
    "setVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.application.FlashComponentWrapper._FlashComponentWrapper__doActivate

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.active

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.addExternalCallback

- Kind: method
- Signature: (self, command, function)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.addExternalCallbacks

- Kind: method
- Signature: (self, commands)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.afterCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.beforeDelete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.component

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.createComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.getMember

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.handleExternalInterfaceCallback

- Kind: method
- Signature: (self, command, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.movie

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.moviePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.movieUid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.removeAllCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.removeExternalCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.removeExternalCallbacks

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.setVisible

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.GUI_CTRL_MODE_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AIMING_ENABLED", 
    "CURSOR_ATTACHED", 
    "CURSOR_DETACHED", 
    "CURSOR_VISIBLE", 
    "GUI_ENABLED", 
    "MOVING_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.application.GameEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.framework.application.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.Scaleform.framework.application.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

### gui.Scaleform.framework.application.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

### gui.Scaleform.framework.application.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

### gui.Scaleform.framework.application.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

### gui.Scaleform.framework.application.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

### gui.Scaleform.framework.application.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

### gui.Scaleform.framework.application.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

### gui.Scaleform.framework.application.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

### gui.Scaleform.framework.application.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

### gui.Scaleform.framework.application.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

### gui.Scaleform.framework.application.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

### gui.Scaleform.framework.application.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.application.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.LoadViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.Scaleform.framework.application.MainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.framework.application.MainWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.Scaleform.framework.application.MainWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.MainWindow"
}

### gui.Scaleform.framework.application.MainWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.MainWindow"
}

### gui.Scaleform.framework.application.ViewEventsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_addListeners", 
    "_dispose", 
    "_handleEvent", 
    "_populate", 
    "_removeListeners", 
    "addWaitingEvent", 
    "handleEvent", 
    "handleWaitingEvents"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.Scaleform.framework.application.ViewEventsListener._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ViewEventsListener"
}

### gui.Scaleform.framework.application.ViewEventsListener._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ViewEventsListener"
}

### gui.Scaleform.framework.application.ViewEventsListener._handleEvent

- Kind: method
- Signature: (self, e)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ViewEventsListener"
}

### gui.Scaleform.framework.application.ViewEventsListener._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ViewEventsListener"
}

### gui.Scaleform.framework.application.ViewEventsListener._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ViewEventsListener"
}

### gui.Scaleform.framework.application.ViewEventsListener.addWaitingEvent

- Kind: method
- Signature: (self, e)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ViewEventsListener"
}

### gui.Scaleform.framework.application.ViewEventsListener.handleEvent

- Kind: method
- Signature: (self, e)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ViewEventsListener"
}

### gui.Scaleform.framework.application.ViewEventsListener.handleWaitingEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.application.ViewEventsListener"
}

### gui.Scaleform.framework.application.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.application._WULF_COMPONENT_CLASS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.framework.application._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._AppEntry__onAppResolutionChanged (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._AppEntry__onMainWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._AppEntry__onScreenResolutionChanged (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._addGameCallbacks (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createCacheManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createColorSchemeManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createContainerManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createContextMenuManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createCursorManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createEventLogMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createGameInputManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createGlobalVarsManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createImageManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createLoaderManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createManagers (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createPopoverManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createSoundManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createToolTipManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createTutorialManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createTweenManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createUILoggerManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createUtilsManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._createVoiceChatManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._getRequiredLibraries (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._loadWaiting (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._removeGameCallbacks (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry._setup (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.active (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.afterCreate (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.attachCursor (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.beforeDelete (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.blurBackgroundViews (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.detachCursor (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.fireEventAfterInitialization (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.getBackgroundAlpha (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.getToolTipMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.isModalViewShown (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.loadView (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.onAsInitializationCompleted (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.printObjectsReport (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setBackgroundAlpha (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setCacheMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setColorSchemeMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setContainerMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setContextMenuMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setCursorMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setEventLogMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setGameInputMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setGlobalVarsMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setImageManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setLoaderMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setMouseEventsEnabled (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setPopoverMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setSoundMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setTextMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setTooltipMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setTutorialMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setTweenMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setUILoggerMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setUtilsMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.setVoiceChatMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.syncCursor (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.unblurBackgroundViews (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.updateScale (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.updateStage (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_METHOD → gui.Scaleform.framework.application.AppEntry.updateTooltip (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.appNS (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.cacheManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.colorManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.containerManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.contextMenuManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.ctrlModeFlags (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.cursorMgr (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.eventLogMgr (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.gameInputManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.graphicsOptimizationManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.imageManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.initialized (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.loaderManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.popoverManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.soundManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.tutorialManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.utilsManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.varsManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.voiceChatManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppEntry.waitingManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry — INHERITS → gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.Scaleform.framework.application.AppEntry — INHERITS → gui.Scaleform.framework.entities.abstract.ApplicationMeta.ApplicationMeta (Runtime class __bases__)
- gui.Scaleform.framework.application.AppLifeCycleEvent — DECLARES_PROPERTY → gui.Scaleform.framework.application.AppLifeCycleEvent.ns (Runtime property descriptor)
- gui.Scaleform.framework.application.AppLifeCycleEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.as_blurBackgroundViewsS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.as_disposeS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.as_isDAAPIInitedS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.as_loadLibrariesS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.as_populateS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.as_registerManagersS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.as_setMouseEventsEnabledS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.as_unblurBackgroundViewsS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.as_updateStageS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.handleGlobalKeyEvent (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.onAsInitializationCompleted (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setCacheMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setColorSchemeMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setContainerMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setContextMenuMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setCursorMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setEventLogMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setGameInputMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setGlobalVarsMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setImageManager (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setLoaderMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setPopoverMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setSoundMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setTextMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setTooltipMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setTutorialMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setTweenMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setUILoggerMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setUtilsMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — DECLARES_METHOD → gui.Scaleform.framework.application.ApplicationMeta.setVoiceChatMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.application.DAAPIRootBridge — DECLARES_METHOD → gui.Scaleform.framework.application.DAAPIRootBridge._onSWFInited (Runtime class dictionary)
- gui.Scaleform.framework.application.DAAPIRootBridge — DECLARES_METHOD → gui.Scaleform.framework.application.DAAPIRootBridge.clear (Runtime class dictionary)
- gui.Scaleform.framework.application.DAAPIRootBridge — DECLARES_METHOD → gui.Scaleform.framework.application.DAAPIRootBridge.setPyScript (Runtime class dictionary)
- gui.Scaleform.framework.application.DAAPIRootBridge — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.application.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.framework.application.FlashComponentWrapper._FlashComponentWrapper__doActivate (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.framework.application.FlashComponentWrapper.active (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.framework.application.FlashComponentWrapper.addExternalCallback (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.framework.application.FlashComponentWrapper.addExternalCallbacks (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.framework.application.FlashComponentWrapper.afterCreate (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.framework.application.FlashComponentWrapper.beforeDelete (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.framework.application.FlashComponentWrapper.close (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.framework.application.FlashComponentWrapper.createComponent (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.framework.application.FlashComponentWrapper.getMember (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.framework.application.FlashComponentWrapper.handleExternalInterfaceCallback (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.framework.application.FlashComponentWrapper.isVisible (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.framework.application.FlashComponentWrapper.removeAllCallbacks (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.framework.application.FlashComponentWrapper.removeExternalCallback (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.framework.application.FlashComponentWrapper.removeExternalCallbacks (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.framework.application.FlashComponentWrapper.setVisible (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_PROPERTY → gui.Scaleform.framework.application.FlashComponentWrapper.component (Runtime property descriptor)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_PROPERTY → gui.Scaleform.framework.application.FlashComponentWrapper.isActive (Runtime property descriptor)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_PROPERTY → gui.Scaleform.framework.application.FlashComponentWrapper.movie (Runtime property descriptor)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_PROPERTY → gui.Scaleform.framework.application.FlashComponentWrapper.moviePath (Runtime property descriptor)
- gui.Scaleform.framework.application.FlashComponentWrapper — DECLARES_PROPERTY → gui.Scaleform.framework.application.FlashComponentWrapper.movieUid (Runtime property descriptor)
- gui.Scaleform.framework.application.FlashComponentWrapper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.application.GUI_CTRL_MODE_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.application.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.framework.application.IGuiLoader — DECLARES_METHOD → gui.Scaleform.framework.application.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.framework.application.IGuiLoader — DECLARES_METHOD → gui.Scaleform.framework.application.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.framework.application.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.application.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.application.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.application.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.application.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.application.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.application.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.application.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.application.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.application.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_METHOD → gui.Scaleform.framework.application.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_METHOD → gui.Scaleform.framework.application.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_METHOD → gui.Scaleform.framework.application.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_METHOD → gui.Scaleform.framework.application.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_METHOD → gui.Scaleform.framework.application.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_METHOD → gui.Scaleform.framework.application.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_METHOD → gui.Scaleform.framework.application.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_METHOD → gui.Scaleform.framework.application.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_METHOD → gui.Scaleform.framework.application.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_METHOD → gui.Scaleform.framework.application.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_METHOD → gui.Scaleform.framework.application.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_METHOD → gui.Scaleform.framework.application.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_METHOD → gui.Scaleform.framework.application.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_METHOD → gui.Scaleform.framework.application.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_METHOD → gui.Scaleform.framework.application.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_METHOD → gui.Scaleform.framework.application.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.framework.application.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.framework.application.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.framework.application.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.framework.application.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.framework.application.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.framework.application.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.framework.application.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.application.LoadViewEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.Scaleform.framework.application.MainView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.framework.application.MainWindow — DECLARES_METHOD → gui.Scaleform.framework.application.MainWindow._finalize (Runtime class dictionary)
- gui.Scaleform.framework.application.MainWindow — DECLARES_METHOD → gui.Scaleform.framework.application.MainWindow._initialize (Runtime class dictionary)
- gui.Scaleform.framework.application.MainWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.Scaleform.framework.application.ViewEventsListener — DECLARES_METHOD → gui.Scaleform.framework.application.ViewEventsListener._addListeners (Runtime class dictionary)
- gui.Scaleform.framework.application.ViewEventsListener — DECLARES_METHOD → gui.Scaleform.framework.application.ViewEventsListener._dispose (Runtime class dictionary)
- gui.Scaleform.framework.application.ViewEventsListener — DECLARES_METHOD → gui.Scaleform.framework.application.ViewEventsListener._handleEvent (Runtime class dictionary)
- gui.Scaleform.framework.application.ViewEventsListener — DECLARES_METHOD → gui.Scaleform.framework.application.ViewEventsListener._populate (Runtime class dictionary)
- gui.Scaleform.framework.application.ViewEventsListener — DECLARES_METHOD → gui.Scaleform.framework.application.ViewEventsListener._removeListeners (Runtime class dictionary)
- gui.Scaleform.framework.application.ViewEventsListener — DECLARES_METHOD → gui.Scaleform.framework.application.ViewEventsListener.addWaitingEvent (Runtime class dictionary)
- gui.Scaleform.framework.application.ViewEventsListener — DECLARES_METHOD → gui.Scaleform.framework.application.ViewEventsListener.handleEvent (Runtime class dictionary)
- gui.Scaleform.framework.application.ViewEventsListener — DECLARES_METHOD → gui.Scaleform.framework.application.ViewEventsListener.handleWaitingEvents (Runtime class dictionary)
- gui.Scaleform.framework.application.ViewEventsListener — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.framework.application.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.application — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.application — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.Scaleform.framework.application — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.framework.application — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.framework.application — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:13Z | runtime_introspection | Read-only REPL inventory: 203 symbols and 206 relationships.
