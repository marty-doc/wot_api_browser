# gui.Scaleform.framework.managers.loaders runtime API

- Module: gui.Scaleform.framework.managers.loaders
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:20Z
- Symbols: 182
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.managers.loaders

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BigWorld", 
    "CONST_CONTAINER", 
    "Event", 
    "GuiImplViewLoadParams", 
    "IGuiLoader", 
    "ITutorialLoader", 
    "LoaderManager", 
    "LoaderManagerMeta", 
    "NO_IMPL_ALIAS", 
    "NO_IMPL_URL", 
    "SFViewLoadParams", 
    "SFWindow", 
    "ScopeTemplates", 
    "SoftException", 
    "UIFrameworkImpl", 
    "UseFading", 
    "View", 
    "ViewImplAdaptor", 
    "ViewKey", 
    "ViewLoadMode", 
    "ViewLoadParams", 
    "ViewOverrider", 
    "ViewSettings", 
    "WulfPackageLayoutAdapter", 
    "_LOADING_VIEW_REGION_COLOR", 
    "_LoadingItem", 
    "_VIEW_REGION_COLOR", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "g_viewOverrider", 
    "logging", 
    "typing", 
    "uniprof", 
    "viewvalues"
  ]
}

### gui.Scaleform.framework.managers.loaders.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.loaders.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.CONST_CONTAINER"
}

### gui.Scaleform.framework.managers.loaders.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.CONST_CONTAINER"
}

### gui.Scaleform.framework.managers.loaders.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.CONST_CONTAINER"
}

### gui.Scaleform.framework.managers.loaders.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.CONST_CONTAINER"
}

### gui.Scaleform.framework.managers.loaders.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.CONST_CONTAINER"
}

### gui.Scaleform.framework.managers.loaders.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.CONST_CONTAINER"
}

### gui.Scaleform.framework.managers.loaders.GuiImplViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_GuiImplViewLoadParams__scope", 
    "_GuiImplViewLoadParams__viewClass", 
    "scope", 
    "uiImpl", 
    "viewClass"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.framework.managers.loaders.GuiImplViewLoadParams.scope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.GuiImplViewLoadParams"
}

### gui.Scaleform.framework.managers.loaders.GuiImplViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.GuiImplViewLoadParams"
}

### gui.Scaleform.framework.managers.loaders.GuiImplViewLoadParams.viewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.GuiImplViewLoadParams"
}

### gui.Scaleform.framework.managers.loaders.IGuiLoader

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

### gui.Scaleform.framework.managers.loaders.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.IGuiLoader"
}

### gui.Scaleform.framework.managers.loaders.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.IGuiLoader"
}

### gui.Scaleform.framework.managers.loaders.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.IGuiLoader"
}

### gui.Scaleform.framework.managers.loaders.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.IGuiLoader"
}

### gui.Scaleform.framework.managers.loaders.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.IGuiLoader"
}

### gui.Scaleform.framework.managers.loaders.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.IGuiLoader"
}

### gui.Scaleform.framework.managers.loaders.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.IGuiLoader"
}

### gui.Scaleform.framework.managers.loaders.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.IGuiLoader"
}

### gui.Scaleform.framework.managers.loaders.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.IGuiLoader"
}

### gui.Scaleform.framework.managers.loaders.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.IGuiLoader"
}

### gui.Scaleform.framework.managers.loaders.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.IGuiLoader"
}

### gui.Scaleform.framework.managers.loaders.ITutorialLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "gui", 
    "hintsManager", 
    "init", 
    "isRunning", 
    "isTutorialStopped", 
    "refuse", 
    "run", 
    "stop", 
    "tutorial", 
    "tutorialID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.loaders.ITutorialLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ITutorialLoader"
}

### gui.Scaleform.framework.managers.loaders.ITutorialLoader.gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ITutorialLoader"
}

### gui.Scaleform.framework.managers.loaders.ITutorialLoader.hintsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ITutorialLoader"
}

### gui.Scaleform.framework.managers.loaders.ITutorialLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ITutorialLoader"
}

### gui.Scaleform.framework.managers.loaders.ITutorialLoader.isRunning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ITutorialLoader"
}

### gui.Scaleform.framework.managers.loaders.ITutorialLoader.isTutorialStopped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ITutorialLoader"
}

### gui.Scaleform.framework.managers.loaders.ITutorialLoader.refuse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ITutorialLoader"
}

### gui.Scaleform.framework.managers.loaders.ITutorialLoader.run

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ITutorialLoader"
}

### gui.Scaleform.framework.managers.loaders.ITutorialLoader.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ITutorialLoader"
}

### gui.Scaleform.framework.managers.loaders.ITutorialLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ITutorialLoader"
}

### gui.Scaleform.framework.managers.loaders.ITutorialLoader.tutorialID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ITutorialLoader"
}

### gui.Scaleform.framework.managers.loaders.LoaderManager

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

### gui.Scaleform.framework.managers.loaders.LoaderManager._LoaderManager__doLoadGuiImplView

- Kind: method
- Signature: (self, loadParams, fadeParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManager"
}

### gui.Scaleform.framework.managers.loaders.LoaderManager._LoaderManager__doLoadSFView

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManager"
}

### gui.Scaleform.framework.managers.loaders.LoaderManager._LoaderManager__handleViewDispose

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManager"
}

### gui.Scaleform.framework.managers.loaders.LoaderManager._LoaderManager__handleViewLoaded

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManager"
}

### gui.Scaleform.framework.managers.loaders.LoaderManager._LoaderManager__onWulfViewLoadError

- Kind: method
- Signature: (self, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManager"
}

### gui.Scaleform.framework.managers.loaders.LoaderManager._LoaderManager__onWulfViewLoaded

- Kind: method
- Signature: (self, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManager"
}

### gui.Scaleform.framework.managers.loaders.LoaderManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManager"
}

### gui.Scaleform.framework.managers.loaders.LoaderManager.cancelLoading

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManager"
}

### gui.Scaleform.framework.managers.loaders.LoaderManager.getViewLoadingItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManager"
}

### gui.Scaleform.framework.managers.loaders.LoaderManager.isModalViewLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManager"
}

### gui.Scaleform.framework.managers.loaders.LoaderManager.isViewLoading

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManager"
}

### gui.Scaleform.framework.managers.loaders.LoaderManager.loadView

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManager"
}

### gui.Scaleform.framework.managers.loaders.LoaderManager.viewInitializationError

- Kind: method
- Signature: (self, alias, viewName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManager"
}

### gui.Scaleform.framework.managers.loaders.LoaderManager.viewLoadCanceled

- Kind: method
- Signature: (self, alias, viewName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManager"
}

### gui.Scaleform.framework.managers.loaders.LoaderManager.viewLoadError

- Kind: method
- Signature: (self, alias, viewName, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManager"
}

### gui.Scaleform.framework.managers.loaders.LoaderManager.viewLoaded

- Kind: method
- Signature: (self, alias, viewName, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManager"
}

### gui.Scaleform.framework.managers.loaders.LoaderManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_cancelLoadViewS", 
    "as_loadViewS", 
    "viewInitializationError", 
    "viewLoadCanceled", 
    "viewLoadError", 
    "viewLoaded"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.managers.loaders.LoaderManagerMeta.as_cancelLoadViewS

- Kind: method
- Signature: (self, viewName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManagerMeta"
}

### gui.Scaleform.framework.managers.loaders.LoaderManagerMeta.as_loadViewS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManagerMeta"
}

### gui.Scaleform.framework.managers.loaders.LoaderManagerMeta.viewInitializationError

- Kind: method
- Signature: (self, alias, viewName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManagerMeta"
}

### gui.Scaleform.framework.managers.loaders.LoaderManagerMeta.viewLoadCanceled

- Kind: method
- Signature: (self, alias, viewName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManagerMeta"
}

### gui.Scaleform.framework.managers.loaders.LoaderManagerMeta.viewLoadError

- Kind: method
- Signature: (self, alias, viewName, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManagerMeta"
}

### gui.Scaleform.framework.managers.loaders.LoaderManagerMeta.viewLoaded

- Kind: method
- Signature: (self, alias, viewName, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.LoaderManagerMeta"
}

### gui.Scaleform.framework.managers.loaders.NO_IMPL_ALIAS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.framework.managers.loaders.NO_IMPL_URL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.framework.managers.loaders.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.framework.managers.loaders.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.SFViewLoadParams"
}

### gui.Scaleform.framework.managers.loaders.SFWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_SFWindow__fireEvent", 
    "_SFWindow__guiLoader", 
    "_SFWindow__loadParams", 
    "_SFWindow__onViewDispose", 
    "_SFWindow__scope", 
    "_SFWindow__view", 
    "_finalize", 
    "args", 
    "content", 
    "getName", 
    "isParamsEqual", 
    "kwargs", 
    "load", 
    "loadParams", 
    "onContentLoaded", 
    "setContent", 
    "setViewLoaded", 
    "showingStatus", 
    "wait", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.Scaleform.framework.managers.loaders.SFWindow._SFWindow__onViewDispose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.SFWindow"
}

### gui.Scaleform.framework.managers.loaders.SFWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.SFWindow"
}

### gui.Scaleform.framework.managers.loaders.SFWindow.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.SFWindow"
}

### gui.Scaleform.framework.managers.loaders.SFWindow.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.SFWindow"
}

### gui.Scaleform.framework.managers.loaders.SFWindow.isParamsEqual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.SFWindow"
}

### gui.Scaleform.framework.managers.loaders.SFWindow.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.SFWindow"
}

### gui.Scaleform.framework.managers.loaders.SFWindow.loadParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.SFWindow"
}

### gui.Scaleform.framework.managers.loaders.SFWindow.setContent

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.SFWindow"
}

### gui.Scaleform.framework.managers.loaders.SFWindow.setViewLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.SFWindow"
}

### gui.Scaleform.framework.managers.loaders.SFWindow.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.SFWindow"
}

### gui.Scaleform.framework.managers.loaders.SFWindow.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.SFWindow"
}

### gui.Scaleform.framework.managers.loaders.SFWindow.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.SFWindow"
}

### gui.Scaleform.framework.managers.loaders.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.framework.managers.loaders.UIFrameworkImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GUI_IMPL", 
    "SCALEFORM", 
    "UNDEFINED", 
    "WULF_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.loaders.UseFading

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_callback", 
    "_currentFunctions", 
    "_fadeManager", 
    "_hide", 
    "_layer", 
    "_show", 
    "_waitForLayoutReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.loaders.View

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__tutorialLoader", 
    "_destroy", 
    "_populate", 
    "alias", 
    "canBeClosed", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "initSoundManager", 
    "isViewModal", 
    "isVisible", 
    "key", 
    "layer", 
    "onFocusIn", 
    "setCurrentScope", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "setupContextHints", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "viewScope"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta", 
    "gui.Scaleform.framework.entities.view_interface.ViewInterface"
  ]
}

### gui.Scaleform.framework.managers.loaders.View._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.getUniqueName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.initSoundManager

- Kind: method
- Signature: (self, soundSpace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.setCurrentScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.setParentWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.setupContextHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.View.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.View"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_ViewImplAdaptor__key", 
    "_ViewImplAdaptor__layer", 
    "_ViewImplAdaptor__loadID", 
    "_ViewImplAdaptor__onStatusChanged", 
    "_ViewImplAdaptor__scope", 
    "_ViewImplAdaptor__startToLoad", 
    "_ViewImplAdaptor__window", 
    "_destroy", 
    "alias", 
    "destroy", 
    "getAlias", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "isLoaded", 
    "isViewModal", 
    "isWindowValid", 
    "key", 
    "layer", 
    "loadView", 
    "setAlias", 
    "setCurrentScope", 
    "setUniqueName", 
    "setView", 
    "settings", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "view", 
    "viewScope"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity", 
    "gui.Scaleform.framework.entities.view_interface.ViewInterface"
  ]
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor._ViewImplAdaptor__onStatusChanged

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor._ViewImplAdaptor__startToLoad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.getUniqueName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.isWindowValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.loadView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.setCurrentScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.setView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.view

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewImplAdaptor"
}

### gui.Scaleform.framework.managers.loaders.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.Scaleform.framework.managers.loaders.ViewLoadMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT", 
    "PRELOAD"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.managers.loaders.ViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ViewLoadParams__loadMode", 
    "_ViewLoadParams__parent", 
    "_ViewLoadParams__viewKey", 
    "loadMode", 
    "parent", 
    "uiImpl", 
    "viewKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.loaders.ViewLoadParams.loadMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
}

### gui.Scaleform.framework.managers.loaders.ViewLoadParams.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
}

### gui.Scaleform.framework.managers.loaders.ViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
}

### gui.Scaleform.framework.managers.loaders.ViewLoadParams.viewKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
}

### gui.Scaleform.framework.managers.loaders.ViewOverrider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ViewOverrider__delegates", 
    "_ViewOverrider__gui", 
    "_ViewOverrider__lastOverrides", 
    "addOverride", 
    "getOverrideData", 
    "isViewOverriden", 
    "onViewOverriden", 
    "removeOverride"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.loaders.ViewOverrider.addOverride

- Kind: method
- Signature: (self, alias, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewOverrider"
}

### gui.Scaleform.framework.managers.loaders.ViewOverrider.getOverrideData

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewOverrider"
}

### gui.Scaleform.framework.managers.loaders.ViewOverrider.isViewOverriden

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewOverrider"
}

### gui.Scaleform.framework.managers.loaders.ViewOverrider.removeOverride

- Kind: method
- Signature: (self, alias, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.ViewOverrider"
}

### gui.Scaleform.framework.managers.loaders.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "_WulfPackageLayoutAdapter__app", 
    "_WulfPackageLayoutAdapter__eManager", 
    "_WulfPackageLayoutAdapter__isDestroyed", 
    "_WulfPackageLayoutAdapter__key", 
    "_WulfPackageLayoutAdapter__loadID", 
    "_WulfPackageLayoutAdapter__onShowingStatusChanged", 
    "_WulfPackageLayoutAdapter__onStatusChanged", 
    "_WulfPackageLayoutAdapter__onViewLoaded", 
    "_WulfPackageLayoutAdapter__scope", 
    "_WulfPackageLayoutAdapter__settings", 
    "_WulfPackageLayoutAdapter__sfWindow", 
    "_WulfPackageLayoutAdapter__window", 
    "_WulfPackageLayoutAdapter__windowLoad", 
    "alias", 
    "content", 
    "create", 
    "destroy", 
    "getAlias", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "initWindow", 
    "isCreated", 
    "isDisposed", 
    "isViewModal", 
    "key", 
    "layer", 
    "load", 
    "onCreated", 
    "onDispose", 
    "onDisposed", 
    "onWulfViewLoadError", 
    "onWulfViewLoaded", 
    "setEnvironment", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "shoudBeWrapped", 
    "uiImpl", 
    "uniqueName", 
    "validate", 
    "viewScope"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.initWindow

- Kind: method
- Signature: (self, windowClass, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.isCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.isDisposed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.setParentWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.shoudBeWrapped

- Kind: method
- Signature: (cls, windowClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.validate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.managers.loaders._LOADING_VIEW_REGION_COLOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.framework.managers.loaders._LoadingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "args", 
    "factoryIdx", 
    "isCancelled", 
    "isModal", 
    "kwargs", 
    "loadMode", 
    "loadParams", 
    "name", 
    "pyEntity", 
    "uid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.loaders._LoadingItem.loadMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders._LoadingItem"
}

### gui.Scaleform.framework.managers.loaders._LoadingItem.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.loaders._LoadingItem"
}

### gui.Scaleform.framework.managers.loaders._VIEW_REGION_COLOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.framework.managers.loaders._logger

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

### gui.Scaleform.framework.managers.loaders.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.Scaleform.framework.managers.loaders.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.GuiImplViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.GuiImplViewLoadParams.scope (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.GuiImplViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.GuiImplViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.GuiImplViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.GuiImplViewLoadParams.viewClass (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.GuiImplViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.IGuiLoader — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.IGuiLoader — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.ITutorialLoader — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ITutorialLoader.fini (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ITutorialLoader — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ITutorialLoader.init (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ITutorialLoader — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ITutorialLoader — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ITutorialLoader.refuse (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ITutorialLoader — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ITutorialLoader.run (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ITutorialLoader — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ITutorialLoader.stop (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ITutorialLoader — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ITutorialLoader.gui (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ITutorialLoader — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ITutorialLoader.hintsManager (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ITutorialLoader — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ITutorialLoader.isRunning (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ITutorialLoader — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ITutorialLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ITutorialLoader — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ITutorialLoader.tutorialID (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ITutorialLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.LoaderManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManagerMeta.as_cancelLoadViewS (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManagerMeta.as_loadViewS (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManagerMeta.viewInitializationError (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManagerMeta.viewLoadCanceled (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManagerMeta.viewLoadError (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManagerMeta.viewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManager._LoaderManager__doLoadGuiImplView (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManager._LoaderManager__doLoadSFView (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManager._LoaderManager__handleViewDispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManager._LoaderManager__handleViewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManager._LoaderManager__onWulfViewLoadError (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManager._LoaderManager__onWulfViewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManager._dispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManager.cancelLoading (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManager.getViewLoadingItem (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManager.isModalViewLoading (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManager.isViewLoading (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManager.loadView (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManager.viewInitializationError (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManager.viewLoadCanceled (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManager.viewLoadError (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManager — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.LoaderManager.viewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.LoaderManager — INHERITS → gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.SFViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.SFWindow — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.SFWindow._SFWindow__onViewDispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.SFWindow — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.SFWindow._finalize (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.SFWindow — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.SFWindow.getName (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.SFWindow — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.SFWindow.isParamsEqual (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.SFWindow — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.SFWindow.load (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.SFWindow — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.SFWindow.setContent (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.SFWindow — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.SFWindow.setViewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.SFWindow — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.SFWindow.wait (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.SFWindow — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.SFWindow.content (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.SFWindow — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.SFWindow.loadParams (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.SFWindow — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.SFWindow.showingStatus (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.SFWindow — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.SFWindow.windowStatus (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.SFWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.UIFrameworkImpl — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.UseFading — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor._ViewImplAdaptor__onStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor._ViewImplAdaptor__startToLoad (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor._destroy (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.destroy (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.getParentWindow (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.getUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.isLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.isViewModal (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.isWindowValid (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.loadView (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.setAlias (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.setCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.setUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.setView (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.alias (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.key (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.layer (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.settings (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.soundManager (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.uniqueName (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.view (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ViewImplAdaptor.viewScope (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — INHERITS → gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.ViewImplAdaptor — INHERITS → gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.ViewLoadMode — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.ViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ViewLoadParams.loadMode (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ViewLoadParams.parent (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.ViewLoadParams.viewKey (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.ViewLoadParams — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.ViewOverrider — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewOverrider.addOverride (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewOverrider — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewOverrider.getOverrideData (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewOverrider — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewOverrider.isViewOverriden (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewOverrider — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.ViewOverrider.removeOverride (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.ViewOverrider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.View._destroy (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.View._populate (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.View.canBeClosed (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.View.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.View.getParentWindow (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.View.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.View.getUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.View.initSoundManager (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.View.isViewModal (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.View.isVisible (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.View.onFocusIn (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.View.setCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.View.setParentWindow (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.View.setSettings (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.View.setUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.View.setupContextHints (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.View.alias (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.View.key (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.View.layer (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.View.settings (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.View.soundManager (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.View.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.View.uniqueName (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.View — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.View.viewScope (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.View — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.View — INHERITS → gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.create (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.destroy (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.getParentWindow (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.initWindow (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.isCreated (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.isDisposed (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.isViewModal (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.load (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.setEnvironment (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.setParentWindow (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.setSettings (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.setUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.shoudBeWrapped (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.validate (Runtime class dictionary)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.alias (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.content (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.key (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.layer (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.settings (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.uniqueName (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter.viewScope (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders.WulfPackageLayoutAdapter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders._LoadingItem — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders._LoadingItem.loadMode (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders._LoadingItem — DECLARES_PROPERTY → gui.Scaleform.framework.managers.loaders._LoadingItem.name (Runtime property descriptor)
- gui.Scaleform.framework.managers.loaders._LoadingItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.loaders — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.managers.loaders — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.framework.managers.loaders — IMPORTS → Event (Runtime module namespace reference)
- gui.Scaleform.framework.managers.loaders — IMPORTS → constants (Runtime module namespace reference)
- gui.Scaleform.framework.managers.loaders — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.framework.managers.loaders — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.framework.managers.loaders — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- gui.Scaleform.framework.managers.loaders — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.framework.managers.loaders — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:20Z | runtime_introspection | Read-only REPL inventory: 182 symbols and 186 relationships.
