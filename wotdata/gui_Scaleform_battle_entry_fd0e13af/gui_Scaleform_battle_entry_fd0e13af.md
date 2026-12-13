# gui.Scaleform.battle_entry runtime API

- Module: gui.Scaleform.battle_entry
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:11Z
- Symbols: 338
- Resources: 0

## Runtime symbols

### gui.Scaleform.battle_entry

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "ADDITIONAL_BATTLE_REQUIRED_LIBRARIES", 
    "AppEntry", 
    "BATTLE_REQUIRED_LIBRARIES", 
    "BattleColorSchemeManager", 
    "BattleEntry", 
    "BattleGameInputMgr", 
    "BattleVoiceChatManager", 
    "BigWorld", 
    "ContainerManager", 
    "ContextMenuManager", 
    "CursorManager", 
    "DAAPIRootBridge", 
    "DEPTH_OF_Battle", 
    "DefaultContainer", 
    "EVENT_BUS_SCOPE", 
    "GlobalVarsManager", 
    "GraphicsOptimizationManager", 
    "GuiGlobalSpaceID", 
    "ImageManager", 
    "InputKeyMode", 
    "LoaderManager", 
    "PopUpContainer", 
    "PopoverManager", 
    "R", 
    "SCALEFORM_SWF_PATH_V3", 
    "ScaleformTutorialManager", 
    "SoundManager", 
    "ToolTip", 
    "TopWindowContainer", 
    "TweenManager", 
    "UILoggerManager", 
    "UtilsManager", 
    "WindowLayer", 
    "absolute_import", 
    "collectBattleEntry", 
    "collectBattleTooltipsBuilders", 
    "uniprof", 
    "weakref"
  ]
}

### gui.Scaleform.battle_entry.AppEntry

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

### gui.Scaleform.battle_entry.AppEntry._AppEntry__onAppResolutionChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._AppEntry__onMainWindowStatusChanged

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._AppEntry__onScreenResolutionChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._addGameCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createCacheManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createColorSchemeManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createContainerManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createContextMenuManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createCursorManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createEventLogMgr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createGameInputManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createGlobalVarsManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createGraphicsOptimizationManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createImageManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createLoaderManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createManagers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createPopoverManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createToolTipManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createTutorialManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createTweenManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createUILoggerManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createUtilsManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._createVoiceChatManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._getRequiredLibraries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._loadWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._removeGameCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._setup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.active

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.afterCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.appNS

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.beforeDelete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.blurBackgroundViews

- Kind: method
- Signature: (self, ownLayer, blurAnimRepeatCount, blurRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.cacheManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.colorManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.containerManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.contextMenuManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.ctrlModeFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.cursorMgr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.detachCursor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.eventLogMgr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.fireEventAfterInitialization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.gameInputManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.getBackgroundAlpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.getToolTipMgr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.graphicsOptimizationManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.imageManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.initialized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.isModalViewShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.loadView

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.loaderManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.onAsInitializationCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.popoverManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.printObjectsReport

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setBackgroundAlpha

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setCacheMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setColorSchemeMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setContainerMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setContextMenuMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setCursorMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setEventLogMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setGameInputMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setGlobalVarsMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setGraphicsOptimizationManager

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setImageManager

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setLoaderMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setMouseEventsEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setPopoverMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setSoundMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setTextMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setTooltipMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setTutorialMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setTweenMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setUILoggerMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setUtilsMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.setVoiceChatMgr

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.tutorialManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.unblurBackgroundViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.updateScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.updateStage

- Kind: method
- Signature: (self, w, h, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.updateTooltip

- Kind: method
- Signature: (self, tooltipData, linkage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.utilsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.varsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.voiceChatManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.waitingManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.BattleColorSchemeManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleColorSchemeManager__onTeamChanged", 
    "_BattleColorSchemeManager__set3DFlagsColors", 
    "_BattleColorSchemeManager__set3DFlagsEmblem", 
    "_dispose", 
    "_populate", 
    "invalidateArenaInfo", 
    "sessionProvider", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.Scaleform.battle_entry.BattleColorSchemeManager._BattleColorSchemeManager__onTeamChanged

- Kind: method
- Signature: (self, teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleColorSchemeManager"
}

### gui.Scaleform.battle_entry.BattleColorSchemeManager._BattleColorSchemeManager__set3DFlagsColors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleColorSchemeManager"
}

### gui.Scaleform.battle_entry.BattleColorSchemeManager._BattleColorSchemeManager__set3DFlagsEmblem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleColorSchemeManager"
}

### gui.Scaleform.battle_entry.BattleColorSchemeManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleColorSchemeManager"
}

### gui.Scaleform.battle_entry.BattleColorSchemeManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleColorSchemeManager"
}

### gui.Scaleform.battle_entry.BattleColorSchemeManager.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleColorSchemeManager"
}

### gui.Scaleform.battle_entry.BattleColorSchemeManager.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleColorSchemeManager"
}

### gui.Scaleform.battle_entry.BattleEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_BattleEntry__getCursorFromContainer", 
    "_createColorSchemeManager", 
    "_createContainerManager", 
    "_createContextMenuManager", 
    "_createCursorManager", 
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
    "enterGuiControlMode", 
    "handleKey", 
    "hasGuiControlModeConsumers", 
    "leaveGuiControlMode", 
    "registerGuiKeyHandler", 
    "unregisterGuiKeyHandler"
  ], 
  "bases": [
    "gui.Scaleform.framework.application.AppEntry"
  ]
}

### gui.Scaleform.battle_entry.BattleEntry._BattleEntry__getCursorFromContainer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._createColorSchemeManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._createContainerManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._createContextMenuManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._createCursorManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._createGlobalVarsManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._createGraphicsOptimizationManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._createImageManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._createLoaderManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._createPopoverManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._createSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._createToolTipManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._createTutorialManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._createTweenManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._createUILoggerManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._createUtilsManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._createVoiceChatManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._getRequiredLibraries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._loadWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry._setup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry.afterCreate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry.beforeDelete

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry.enterGuiControlMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry.hasGuiControlModeConsumers

- Kind: method
- Signature: (self, *consumersIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry.leaveGuiControlMode

- Kind: method
- Signature: (self, consumerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry.registerGuiKeyHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleEntry.unregisterGuiKeyHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

### gui.Scaleform.battle_entry.BattleGameInputMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleGameInputMgr__consumers", 
    "_BattleGameInputMgr__ctrlModeName", 
    "_BattleGameInputMgr__keyHandlers", 
    "commendationsCtrl", 
    "enterGuiControlMode", 
    "guiSessionProvider", 
    "handleKey", 
    "hasGuiControlModeConsumers", 
    "leaveGuiControlMode", 
    "registerGuiKeyHandler", 
    "start", 
    "stop", 
    "unregisterGuiKeyHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.battle_entry.BattleGameInputMgr.enterGuiControlMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleGameInputMgr"
}

### gui.Scaleform.battle_entry.BattleGameInputMgr.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleGameInputMgr"
}

### gui.Scaleform.battle_entry.BattleGameInputMgr.hasGuiControlModeConsumers

- Kind: method
- Signature: (self, *consumersIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleGameInputMgr"
}

### gui.Scaleform.battle_entry.BattleGameInputMgr.leaveGuiControlMode

- Kind: method
- Signature: (self, consumerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleGameInputMgr"
}

### gui.Scaleform.battle_entry.BattleGameInputMgr.registerGuiKeyHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleGameInputMgr"
}

### gui.Scaleform.battle_entry.BattleGameInputMgr.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleGameInputMgr"
}

### gui.Scaleform.battle_entry.BattleGameInputMgr.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleGameInputMgr"
}

### gui.Scaleform.battle_entry.BattleGameInputMgr.unregisterGuiKeyHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleGameInputMgr"
}

### gui.Scaleform.battle_entry.BattleVoiceChatManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_onViewAdded", 
    "_showChatInitErrorMessage", 
    "_showChatInitSuccessMessage"
  ], 
  "bases": [
    "gui.Scaleform.managers.voice_chat.BaseVoiceChatManager"
  ]
}

### gui.Scaleform.battle_entry.BattleVoiceChatManager._onViewAdded

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleVoiceChatManager"
}

### gui.Scaleform.battle_entry.BattleVoiceChatManager._showChatInitErrorMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleVoiceChatManager"
}

### gui.Scaleform.battle_entry.BattleVoiceChatManager._showChatInitSuccessMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.BattleVoiceChatManager"
}

### gui.Scaleform.battle_entry.ContainerManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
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

### gui.Scaleform.battle_entry.ContainerManager._ContainerManager__addLoadingView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager._ContainerManager__addViewToCache

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager._ContainerManager__onViewLoadInit

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager._ContainerManager__onViewLoaded

- Kind: method
- Signature: (self, pyView, loadParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager._ContainerManager__showAndInitializeView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.closePopUps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.destroyViews

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.getView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.getViewByKey

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.getVisibleLayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.hideContainers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.isContainerShown

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.isModalViewsIsExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.isViewAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.isViewCreated

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.isViewInCache

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.load

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.loadChain

- Kind: method
- Signature: (self, chainItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.registerViewContainer

- Kind: method
- Signature: (self, layer, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.setVisibleLayers

- Kind: method
- Signature: (self, layerList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.showContainers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.unregisterViewContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContextMenuManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### gui.Scaleform.battle_entry.ContextMenuManager._ContextMenuManager__disposeHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

### gui.Scaleform.battle_entry.ContextMenuManager._ContextMenuManager__isMenuActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

### gui.Scaleform.battle_entry.ContextMenuManager._ContextMenuManager__onKeyDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

### gui.Scaleform.battle_entry.ContextMenuManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

### gui.Scaleform.battle_entry.ContextMenuManager._onOptionsChanged

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

### gui.Scaleform.battle_entry.ContextMenuManager._sendOptionsToFlash

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

### gui.Scaleform.battle_entry.ContextMenuManager.getCurrentHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

### gui.Scaleform.battle_entry.ContextMenuManager.onHide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

### gui.Scaleform.battle_entry.ContextMenuManager.onOptionSelect

- Kind: method
- Signature: (self, optionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

### gui.Scaleform.battle_entry.ContextMenuManager.pyHide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

### gui.Scaleform.battle_entry.ContextMenuManager.requestOptions

- Kind: method
- Signature: (self, handlerType, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

### gui.Scaleform.battle_entry.ContextMenuManager.show

- Kind: method
- Signature: (self, menuType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

### gui.Scaleform.battle_entry.CursorManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### gui.Scaleform.battle_entry.CursorManager._CursorManager__restoreDeviceMousePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

### gui.Scaleform.battle_entry.CursorManager._CursorManager__saveDeviceMousePosition

- Kind: method
- Signature: (self, mouseLeft, mouseTop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

### gui.Scaleform.battle_entry.CursorManager._CursorManager__setSFMousePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

### gui.Scaleform.battle_entry.CursorManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

### gui.Scaleform.battle_entry.CursorManager.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

### gui.Scaleform.battle_entry.CursorManager.detachCursor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

### gui.Scaleform.battle_entry.CursorManager.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

### gui.Scaleform.battle_entry.CursorManager.resetMousePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

### gui.Scaleform.battle_entry.CursorManager.setCursorForced

- Kind: method
- Signature: (self, cursor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

### gui.Scaleform.battle_entry.CursorManager.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

### gui.Scaleform.battle_entry.CursorManager.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

### gui.Scaleform.battle_entry.DAAPIRootBridge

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

### gui.Scaleform.battle_entry.DAAPIRootBridge._onSWFInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.DAAPIRootBridge"
}

### gui.Scaleform.battle_entry.DAAPIRootBridge.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.DAAPIRootBridge"
}

### gui.Scaleform.battle_entry.DAAPIRootBridge.setPyScript

- Kind: method
- Signature: (self, pyScript)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.DAAPIRootBridge"
}

### gui.Scaleform.battle_entry.DEPTH_OF_Battle

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.battle_entry.DefaultContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_onViewCreated", 
    "_setMainView"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.SingleViewContainer"
  ]
}

### gui.Scaleform.battle_entry.DefaultContainer._onViewCreated

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.DefaultContainer"
}

### gui.Scaleform.battle_entry.DefaultContainer._setMainView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.DefaultContainer"
}

### gui.Scaleform.battle_entry.EVENT_BUS_SCOPE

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

### gui.Scaleform.battle_entry.GlobalVarsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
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

### gui.Scaleform.battle_entry.GlobalVarsManager.getLocaleOverride

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isAsia

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isChina

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isDevelopment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isFreeXpToTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isInRoaming

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isKorea

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isLoginLoadedAtFirstTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isPersonalMissionsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isRentalsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isRoamingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isShowLangaugeBar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isShowLoginRssFeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isShowServerStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isTradeInEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isTutorialRunning

- Kind: method
- Signature: (self, tutorialID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isVehicleRestoreEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GlobalVarsManager.isWalletAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

### gui.Scaleform.battle_entry.GraphicsOptimizationManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### gui.Scaleform.battle_entry.GraphicsOptimizationManager._GraphicsOptimizationManager__handleGuiVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

### gui.Scaleform.battle_entry.GraphicsOptimizationManager._GraphicsOptimizationManager__onSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

### gui.Scaleform.battle_entry.GraphicsOptimizationManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

### gui.Scaleform.battle_entry.GraphicsOptimizationManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

### gui.Scaleform.battle_entry.GraphicsOptimizationManager.getEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

### gui.Scaleform.battle_entry.GraphicsOptimizationManager.isOptimizationAvailable

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

### gui.Scaleform.battle_entry.GraphicsOptimizationManager.isOptimizationEnabled

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

### gui.Scaleform.battle_entry.GraphicsOptimizationManager.registerOptimizationArea

- Kind: method
- Signature: (self, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

### gui.Scaleform.battle_entry.GraphicsOptimizationManager.switchOptimizationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

### gui.Scaleform.battle_entry.GraphicsOptimizationManager.unregisterOptimizationArea

- Kind: method
- Signature: (self, optimizationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

### gui.Scaleform.battle_entry.GraphicsOptimizationManager.updateOptimizationArea

- Kind: method
- Signature: (self, optimizationID, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

### gui.Scaleform.battle_entry.GuiGlobalSpaceID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.Scaleform.battle_entry.ImageManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.Scaleform.battle_entry.ImageManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ImageManager"
}

### gui.Scaleform.battle_entry.ImageManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ImageManager"
}

### gui.Scaleform.battle_entry.ImageManager.loadImages

- Kind: method
- Signature: (self, sourceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ImageManager"
}

### gui.Scaleform.battle_entry.ImageManager.unloadImages

- Kind: method
- Signature: (self, sourceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ImageManager"
}

### gui.Scaleform.battle_entry.InputKeyMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "IGNORE_RESULT", 
    "NO_HANDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.battle_entry.LoaderManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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

### gui.Scaleform.battle_entry.LoaderManager._LoaderManager__doLoadGuiImplView

- Kind: method
- Signature: (self, loadParams, fadeParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager._LoaderManager__doLoadSFView

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager._LoaderManager__handleViewDispose

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager._LoaderManager__handleViewLoaded

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager._LoaderManager__onWulfViewLoadError

- Kind: method
- Signature: (self, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager._LoaderManager__onWulfViewLoaded

- Kind: method
- Signature: (self, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager.cancelLoading

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager.getViewLoadingItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager.isModalViewLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager.isViewLoading

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager.loadView

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager.viewInitializationError

- Kind: method
- Signature: (self, alias, viewName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager.viewLoadCanceled

- Kind: method
- Signature: (self, alias, viewName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager.viewLoadError

- Kind: method
- Signature: (self, alias, viewName, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager.viewLoaded

- Kind: method
- Signature: (self, alias, viewName, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.PopUpContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.ViewContainer"
  ]
}

### gui.Scaleform.battle_entry.PopoverManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.Scaleform.battle_entry.PopoverManager._PopoverManager__handlerDestroyPopover

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.PopoverManager"
}

### gui.Scaleform.battle_entry.PopoverManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.PopoverManager"
}

### gui.Scaleform.battle_entry.PopoverManager.requestHidePopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.PopoverManager"
}

### gui.Scaleform.battle_entry.PopoverManager.requestShowPopover

- Kind: method
- Signature: (self, alias, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.PopoverManager"
}

### gui.Scaleform.battle_entry.SCALEFORM_SWF_PATH_V3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.battle_entry.ScaleformTutorialManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.Scaleform.battle_entry.ScaleformTutorialManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ScaleformTutorialManager"
}

### gui.Scaleform.battle_entry.ScaleformTutorialManager.onComponentDisposed

- Kind: method
- Signature: (self, componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ScaleformTutorialManager"
}

### gui.Scaleform.battle_entry.ScaleformTutorialManager.onComponentFound

- Kind: method
- Signature: (self, componentId, viewTutorialId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ScaleformTutorialManager"
}

### gui.Scaleform.battle_entry.ScaleformTutorialManager.onEffectCompleted

- Kind: method
- Signature: (self, componentId, effectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ScaleformTutorialManager"
}

### gui.Scaleform.battle_entry.ScaleformTutorialManager.onTriggerActivated

- Kind: method
- Signature: (self, componentId, triggerId, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ScaleformTutorialManager"
}

### gui.Scaleform.battle_entry.SoundManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.Scaleform.battle_entry.SoundManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.SoundManager"
}

### gui.Scaleform.battle_entry.SoundManager.playControlSound

- Kind: method
- Signature: (self, state, eventType, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.SoundManager"
}

### gui.Scaleform.battle_entry.SoundManager.playEffectSound

- Kind: method
- Signature: (self, effectName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.SoundManager"
}

### gui.Scaleform.battle_entry.SoundManager.soundEventHandler

- Kind: method
- Signature: (self, soundsTypeSection, state, eventType, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.SoundManager"
}

### gui.Scaleform.battle_entry.ToolTip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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

### gui.Scaleform.battle_entry.ToolTip._ToolTip__cacheTooltipData

- Kind: method
- Signature: (self, tooltipType, tooltipID, args, stateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip._ToolTip__destroyTooltipWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip._ToolTip__onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip._ToolTip__onAppCreating

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip._ToolTip__onGUISpaceEntered

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip._onWulfWindowStatusChanged

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip.getTypedTooltipDefaultBuildArgs

- Kind: method
- Signature: (self, tooltipType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip.isReadyToHandleKey

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip.isSupportAdvanced

- Kind: method
- Signature: (self, tooltipType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip.onCreateComplexTooltip

- Kind: method
- Signature: (self, tooltipId, stateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip.onCreateTypedTooltip

- Kind: method
- Signature: (self, tooltipType, args, stateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip.onCreateWulfTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip.onHideTooltip

- Kind: method
- Signature: (self, tooltipId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip.show

- Kind: method
- Signature: (self, data, linkage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip.tooltipWindow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.TopWindowContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addView", 
    "clear", 
    "removeView"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.PopUpContainer"
  ]
}

### gui.Scaleform.battle_entry.TopWindowContainer.addView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TopWindowContainer"
}

### gui.Scaleform.battle_entry.TopWindowContainer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TopWindowContainer"
}

### gui.Scaleform.battle_entry.TopWindowContainer.removeView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TopWindowContainer"
}

### gui.Scaleform.battle_entry.TweenManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### gui.Scaleform.battle_entry.TweenManager._TweenManager__checkRequiredValues

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

### gui.Scaleform.battle_entry.TweenManager._TweenManager__clearPlayStackElement

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

### gui.Scaleform.battle_entry.TweenManager._TweenManager__loadTweenConstraintsXML

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

### gui.Scaleform.battle_entry.TweenManager._TweenManager__onTweenStarted

- Kind: method
- Signature: (self, tween)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

### gui.Scaleform.battle_entry.TweenManager._TweenManager__updatePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

### gui.Scaleform.battle_entry.TweenManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

### gui.Scaleform.battle_entry.TweenManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

### gui.Scaleform.battle_entry.TweenManager.checkAnimProps

- Kind: method
- Signature: (self, startData, deltaData, ratio)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

### gui.Scaleform.battle_entry.TweenManager.createTween

- Kind: method
- Signature: (self, tween)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

### gui.Scaleform.battle_entry.TweenManager.disposeAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

### gui.Scaleform.battle_entry.TweenManager.disposeTween

- Kind: method
- Signature: (self, tweenOnDispose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

### gui.Scaleform.battle_entry.TweenManager.isTweenInStack

- Kind: method
- Signature: (self, tween)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

### gui.Scaleform.battle_entry.TweenManager.pauseAllTween

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

### gui.Scaleform.battle_entry.TweenManager.playAllTween

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

### gui.Scaleform.battle_entry.TweenManager.resetAllTweens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

### gui.Scaleform.battle_entry.UILoggerManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_logger", 
    "onLog"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.UILoggerManagerMeta.UILoggerManagerMeta"
  ]
}

### gui.Scaleform.battle_entry.UILoggerManager.onLog

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UILoggerManager"
}

### gui.Scaleform.battle_entry.UtilsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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

### gui.Scaleform.battle_entry.UtilsManager._UtilsManager__isKeyboardKey

- Kind: method
- Signature: (self, inKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager._UtilsManager__unregisterMrgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager.changeStringCasing

- Kind: method
- Signature: (self, string, isUpper, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager.getAbsoluteUrl

- Kind: method
- Signature: (cls, relativeUrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager.getCharFromVirtualKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager.getFirstDayOfWeek

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager.getGUINations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager.getHtmlIconText

- Kind: method
- Signature: (cls, properties)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager.getMonthsNames

- Kind: method
- Signature: (self, full, isUpper, isLower)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager.getNationIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager.getNationNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager.getWeekDayNames

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager.intToStringWithPrefixPatern

- Kind: method
- Signature: (self, value, count, fill)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager.isTwelveHoursFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager.mapScaleformToVirtualKey

- Kind: method
- Signature: (self, inKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager.registerTextManager

- Kind: method
- Signature: (self, flashObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.UtilsManager.textManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

### gui.Scaleform.battle_entry.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### gui.Scaleform.battle_entry.collectBattleEntry

- Kind: function
- Signature: (arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.battle_entry.collectBattleTooltipsBuilders

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._AppEntry__onAppResolutionChanged (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._AppEntry__onMainWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._AppEntry__onScreenResolutionChanged (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._addGameCallbacks (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createCacheManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createColorSchemeManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createContainerManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createContextMenuManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createCursorManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createEventLogMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createGameInputManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createGlobalVarsManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createImageManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createLoaderManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createManagers (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createPopoverManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createSoundManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createToolTipManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createTutorialManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createTweenManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createUILoggerManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createUtilsManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._createVoiceChatManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._getRequiredLibraries (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._loadWaiting (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._removeGameCallbacks (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry._setup (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.active (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.afterCreate (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.attachCursor (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.beforeDelete (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.blurBackgroundViews (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.detachCursor (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.fireEventAfterInitialization (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.getBackgroundAlpha (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.getToolTipMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.isModalViewShown (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.loadView (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.onAsInitializationCompleted (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.printObjectsReport (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setBackgroundAlpha (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setCacheMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setColorSchemeMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setContainerMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setContextMenuMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setCursorMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setEventLogMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setGameInputMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setGlobalVarsMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setImageManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setLoaderMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setMouseEventsEnabled (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setPopoverMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setSoundMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setTextMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setTooltipMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setTutorialMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setTweenMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setUILoggerMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setUtilsMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.setVoiceChatMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.syncCursor (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.unblurBackgroundViews (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.updateScale (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.updateStage (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.AppEntry.updateTooltip (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.appNS (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.cacheManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.colorManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.containerManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.contextMenuManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.ctrlModeFlags (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.cursorMgr (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.eventLogMgr (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.gameInputManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.graphicsOptimizationManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.imageManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.initialized (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.loaderManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.popoverManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.soundManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.tutorialManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.utilsManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.varsManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.voiceChatManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — DECLARES_PROPERTY → gui.Scaleform.battle_entry.AppEntry.waitingManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry — INHERITS → gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.Scaleform.battle_entry.AppEntry — INHERITS → gui.Scaleform.framework.entities.abstract.ApplicationMeta.ApplicationMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.BattleColorSchemeManager — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleColorSchemeManager._BattleColorSchemeManager__onTeamChanged (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleColorSchemeManager — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleColorSchemeManager._BattleColorSchemeManager__set3DFlagsColors (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleColorSchemeManager — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleColorSchemeManager._BattleColorSchemeManager__set3DFlagsEmblem (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleColorSchemeManager — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleColorSchemeManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleColorSchemeManager — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleColorSchemeManager._populate (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleColorSchemeManager — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleColorSchemeManager.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleColorSchemeManager — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleColorSchemeManager.update (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleColorSchemeManager — INHERITS → gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager (Runtime class __bases__)
- gui.Scaleform.battle_entry.BattleColorSchemeManager — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._BattleEntry__getCursorFromContainer (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._createColorSchemeManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._createContainerManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._createContextMenuManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._createCursorManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._createGlobalVarsManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._createGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._createImageManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._createLoaderManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._createPopoverManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._createSoundManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._createToolTipManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._createTutorialManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._createTweenManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._createUILoggerManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._createUtilsManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._createVoiceChatManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._getRequiredLibraries (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._loadWaiting (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry._setup (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry.afterCreate (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry.beforeDelete (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry.enterGuiControlMode (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry.handleKey (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry.hasGuiControlModeConsumers (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry.leaveGuiControlMode (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry.registerGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleEntry.unregisterGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry — INHERITS → gui.Scaleform.framework.application.AppEntry (Runtime class __bases__)
- gui.Scaleform.battle_entry.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleGameInputMgr.enterGuiControlMode (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleGameInputMgr.handleKey (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleGameInputMgr.hasGuiControlModeConsumers (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleGameInputMgr.leaveGuiControlMode (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleGameInputMgr.registerGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleGameInputMgr.start (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleGameInputMgr.stop (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleGameInputMgr.unregisterGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleGameInputMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.battle_entry.BattleVoiceChatManager — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleVoiceChatManager._onViewAdded (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleVoiceChatManager — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleVoiceChatManager._showChatInitErrorMessage (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleVoiceChatManager — DECLARES_METHOD → gui.Scaleform.battle_entry.BattleVoiceChatManager._showChatInitSuccessMessage (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleVoiceChatManager — INHERITS → gui.Scaleform.managers.voice_chat.BaseVoiceChatManager (Runtime class __bases__)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager._ContainerManager__addLoadingView (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager._ContainerManager__addViewToCache (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager._ContainerManager__onViewLoadInit (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager._ContainerManager__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager._ContainerManager__showAndInitializeView (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.clear (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.closePopUps (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.destroyViews (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.getContainer (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.getView (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.getViewByKey (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.getVisibleLayers (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.hideContainers (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.isContainerShown (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.isModalViewsIsExists (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.isViewAvailable (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.isViewCreated (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.isViewInCache (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.load (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.loadChain (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.registerViewContainer (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.setVisibleLayers (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.showContainers (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContainerManager.unregisterViewContainer (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager — INHERITS → gui.Scaleform.framework.entities.abstract.ContainerManagerMeta.ContainerManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.ContainerManager — INHERITS → gui.Scaleform.framework.managers.containers.IContainerManager (Runtime class __bases__)
- gui.Scaleform.battle_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContextMenuManager._ContextMenuManager__disposeHandler (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContextMenuManager._ContextMenuManager__isMenuActive (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContextMenuManager._ContextMenuManager__onKeyDown (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContextMenuManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContextMenuManager._onOptionsChanged (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContextMenuManager._sendOptionsToFlash (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContextMenuManager.getCurrentHandler (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContextMenuManager.onHide (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContextMenuManager.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContextMenuManager.pyHide (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContextMenuManager.requestOptions (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ContextMenuManager.show (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager — INHERITS → gui.Scaleform.framework.entities.abstract.ContextMenuManagerMeta.ContextMenuManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.battle_entry.CursorManager._CursorManager__restoreDeviceMousePosition (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.battle_entry.CursorManager._CursorManager__saveDeviceMousePosition (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.battle_entry.CursorManager._CursorManager__setSFMousePosition (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.battle_entry.CursorManager._populate (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.battle_entry.CursorManager.attachCursor (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.battle_entry.CursorManager.detachCursor (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.battle_entry.CursorManager.hide (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.battle_entry.CursorManager.resetMousePosition (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.battle_entry.CursorManager.setCursorForced (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.battle_entry.CursorManager.show (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager — DECLARES_METHOD → gui.Scaleform.battle_entry.CursorManager.syncCursor (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager — INHERITS → gui.Scaleform.framework.entities.abstract.CursorManagerMeta.CursorManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.DAAPIRootBridge — DECLARES_METHOD → gui.Scaleform.battle_entry.DAAPIRootBridge._onSWFInited (Runtime class dictionary)
- gui.Scaleform.battle_entry.DAAPIRootBridge — DECLARES_METHOD → gui.Scaleform.battle_entry.DAAPIRootBridge.clear (Runtime class dictionary)
- gui.Scaleform.battle_entry.DAAPIRootBridge — DECLARES_METHOD → gui.Scaleform.battle_entry.DAAPIRootBridge.setPyScript (Runtime class dictionary)
- gui.Scaleform.battle_entry.DAAPIRootBridge — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.battle_entry.DefaultContainer — DECLARES_METHOD → gui.Scaleform.battle_entry.DefaultContainer._onViewCreated (Runtime class dictionary)
- gui.Scaleform.battle_entry.DefaultContainer — DECLARES_METHOD → gui.Scaleform.battle_entry.DefaultContainer._setMainView (Runtime class dictionary)
- gui.Scaleform.battle_entry.DefaultContainer — INHERITS → gui.Scaleform.framework.managers.containers.SingleViewContainer (Runtime class __bases__)
- gui.Scaleform.battle_entry.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.getLocaleOverride (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isAsia (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isChina (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isDevelopment (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isFreeXpToTankman (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isInRoaming (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isKorea (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isLoginLoadedAtFirstTime (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isPersonalMissionsEnabled (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isRentalsEnabled (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isRoamingEnabled (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isShowLangaugeBar (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isShowLoginRssFeed (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isShowServerStats (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isTradeInEnabled (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isTutorialRunning (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isVehicleRestoreEnabled (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GlobalVarsManager.isWalletAvailable (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager — INHERITS → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GraphicsOptimizationManager._GraphicsOptimizationManager__handleGuiVisibility (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GraphicsOptimizationManager._GraphicsOptimizationManager__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GraphicsOptimizationManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GraphicsOptimizationManager._populate (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GraphicsOptimizationManager.getEnable (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GraphicsOptimizationManager.isOptimizationAvailable (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GraphicsOptimizationManager.isOptimizationEnabled (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GraphicsOptimizationManager.registerOptimizationArea (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GraphicsOptimizationManager.switchOptimizationEnabled (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GraphicsOptimizationManager.unregisterOptimizationArea (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager — DECLARES_METHOD → gui.Scaleform.battle_entry.GraphicsOptimizationManager.updateOptimizationArea (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager — INHERITS → gui.Scaleform.framework.entities.abstract.GraphicsOptimizationManagerMeta.GraphicsOptimizationManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.GuiGlobalSpaceID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.battle_entry.ImageManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ImageManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.ImageManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ImageManager._populate (Runtime class dictionary)
- gui.Scaleform.battle_entry.ImageManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ImageManager.loadImages (Runtime class dictionary)
- gui.Scaleform.battle_entry.ImageManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ImageManager.unloadImages (Runtime class dictionary)
- gui.Scaleform.battle_entry.ImageManager — INHERITS → gui.Scaleform.framework.entities.abstract.ImageManagerMeta.ImageManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.InputKeyMode — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.battle_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.battle_entry.LoaderManager._LoaderManager__doLoadGuiImplView (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.battle_entry.LoaderManager._LoaderManager__doLoadSFView (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.battle_entry.LoaderManager._LoaderManager__handleViewDispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.battle_entry.LoaderManager._LoaderManager__handleViewLoaded (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.battle_entry.LoaderManager._LoaderManager__onWulfViewLoadError (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.battle_entry.LoaderManager._LoaderManager__onWulfViewLoaded (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.battle_entry.LoaderManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.battle_entry.LoaderManager.cancelLoading (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.battle_entry.LoaderManager.getViewLoadingItem (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.battle_entry.LoaderManager.isModalViewLoading (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.battle_entry.LoaderManager.isViewLoading (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.battle_entry.LoaderManager.loadView (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.battle_entry.LoaderManager.viewInitializationError (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.battle_entry.LoaderManager.viewLoadCanceled (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.battle_entry.LoaderManager.viewLoadError (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager — DECLARES_METHOD → gui.Scaleform.battle_entry.LoaderManager.viewLoaded (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager — INHERITS → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.PopUpContainer — INHERITS → gui.Scaleform.framework.managers.containers.ViewContainer (Runtime class __bases__)
- gui.Scaleform.battle_entry.PopoverManager — DECLARES_METHOD → gui.Scaleform.battle_entry.PopoverManager._PopoverManager__handlerDestroyPopover (Runtime class dictionary)
- gui.Scaleform.battle_entry.PopoverManager — DECLARES_METHOD → gui.Scaleform.battle_entry.PopoverManager.destroy (Runtime class dictionary)
- gui.Scaleform.battle_entry.PopoverManager — DECLARES_METHOD → gui.Scaleform.battle_entry.PopoverManager.requestHidePopover (Runtime class dictionary)
- gui.Scaleform.battle_entry.PopoverManager — DECLARES_METHOD → gui.Scaleform.battle_entry.PopoverManager.requestShowPopover (Runtime class dictionary)
- gui.Scaleform.battle_entry.PopoverManager — INHERITS → gui.Scaleform.framework.entities.abstract.PopoverManagerMeta.PopoverManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.ScaleformTutorialManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ScaleformTutorialManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.ScaleformTutorialManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ScaleformTutorialManager.onComponentDisposed (Runtime class dictionary)
- gui.Scaleform.battle_entry.ScaleformTutorialManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ScaleformTutorialManager.onComponentFound (Runtime class dictionary)
- gui.Scaleform.battle_entry.ScaleformTutorialManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ScaleformTutorialManager.onEffectCompleted (Runtime class dictionary)
- gui.Scaleform.battle_entry.ScaleformTutorialManager — DECLARES_METHOD → gui.Scaleform.battle_entry.ScaleformTutorialManager.onTriggerActivated (Runtime class dictionary)
- gui.Scaleform.battle_entry.ScaleformTutorialManager — INHERITS → gui.Scaleform.framework.entities.abstract.TutorialManagerMeta.TutorialManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.SoundManager — DECLARES_METHOD → gui.Scaleform.battle_entry.SoundManager._populate (Runtime class dictionary)
- gui.Scaleform.battle_entry.SoundManager — DECLARES_METHOD → gui.Scaleform.battle_entry.SoundManager.playControlSound (Runtime class dictionary)
- gui.Scaleform.battle_entry.SoundManager — DECLARES_METHOD → gui.Scaleform.battle_entry.SoundManager.playEffectSound (Runtime class dictionary)
- gui.Scaleform.battle_entry.SoundManager — DECLARES_METHOD → gui.Scaleform.battle_entry.SoundManager.soundEventHandler (Runtime class dictionary)
- gui.Scaleform.battle_entry.SoundManager — INHERITS → gui.Scaleform.framework.entities.abstract.SoundManagerMeta.SoundManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip._ToolTip__cacheTooltipData (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip._ToolTip__destroyTooltipWindow (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip._ToolTip__onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip._ToolTip__onAppCreating (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip._ToolTip__onGUISpaceEntered (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip._onWulfWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip._populate (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip.getTypedTooltipDefaultBuildArgs (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip.handleKeyEvent (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip.hide (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip.isReadyToHandleKey (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip.isSupportAdvanced (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip.onCreateComplexTooltip (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip.onCreateTypedTooltip (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip.onCreateWulfTooltip (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip.onHideTooltip (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_METHOD → gui.Scaleform.battle_entry.ToolTip.show (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip — DECLARES_PROPERTY → gui.Scaleform.battle_entry.ToolTip.tooltipWindow (Runtime property descriptor)
- gui.Scaleform.battle_entry.ToolTip — INHERITS → gui.Scaleform.framework.entities.abstract.ToolTipMgrMeta.ToolTipMgrMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.TopWindowContainer — DECLARES_METHOD → gui.Scaleform.battle_entry.TopWindowContainer.addView (Runtime class dictionary)
- gui.Scaleform.battle_entry.TopWindowContainer — DECLARES_METHOD → gui.Scaleform.battle_entry.TopWindowContainer.clear (Runtime class dictionary)
- gui.Scaleform.battle_entry.TopWindowContainer — DECLARES_METHOD → gui.Scaleform.battle_entry.TopWindowContainer.removeView (Runtime class dictionary)
- gui.Scaleform.battle_entry.TopWindowContainer — INHERITS → gui.Scaleform.framework.managers.containers.PopUpContainer (Runtime class __bases__)
- gui.Scaleform.battle_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.battle_entry.TweenManager._TweenManager__checkRequiredValues (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.battle_entry.TweenManager._TweenManager__clearPlayStackElement (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.battle_entry.TweenManager._TweenManager__loadTweenConstraintsXML (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.battle_entry.TweenManager._TweenManager__onTweenStarted (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.battle_entry.TweenManager._TweenManager__updatePosition (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.battle_entry.TweenManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.battle_entry.TweenManager._populate (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.battle_entry.TweenManager.checkAnimProps (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.battle_entry.TweenManager.createTween (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.battle_entry.TweenManager.disposeAll (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.battle_entry.TweenManager.disposeTween (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.battle_entry.TweenManager.isTweenInStack (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.battle_entry.TweenManager.pauseAllTween (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.battle_entry.TweenManager.playAllTween (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager — DECLARES_METHOD → gui.Scaleform.battle_entry.TweenManager.resetAllTweens (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager — INHERITS → gui.Scaleform.framework.entities.abstract.TweenManagerMeta.TweenManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.UILoggerManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UILoggerManager.onLog (Runtime class dictionary)
- gui.Scaleform.battle_entry.UILoggerManager — INHERITS → gui.Scaleform.framework.entities.abstract.UILoggerManagerMeta.UILoggerManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager._UtilsManager__isKeyboardKey (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager._UtilsManager__unregisterMrgs (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager.changeStringCasing (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager.destroy (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager.getAbsoluteUrl (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager.getCharFromVirtualKey (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager.getFirstDayOfWeek (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager.getGUINations (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager.getHtmlIconText (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager.getMonthsNames (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager.getNationIndices (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager.getNationNames (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager.getWeekDayNames (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager.intToStringWithPrefixPatern (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager.isTwelveHoursFormat (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager.mapScaleformToVirtualKey (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_METHOD → gui.Scaleform.battle_entry.UtilsManager.registerTextManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager — DECLARES_PROPERTY → gui.Scaleform.battle_entry.UtilsManager.textManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.UtilsManager — INHERITS → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.battle_entry — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.battle_entry — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- gui.Scaleform.battle_entry — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:11Z | runtime_introspection | Read-only REPL inventory: 338 symbols and 339 relationships.
