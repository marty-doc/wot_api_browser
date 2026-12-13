# gui.impl.common.browser runtime API

- Module: gui.impl.common.browser
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:34Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### gui.impl.common.browser

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "Browser", 
    "BrowserModel", 
    "BrowserSettings", 
    "BrowserState", 
    "BrowserViewWebHandlers", 
    "Event", 
    "IBrowserController", 
    "PageState", 
    "R", 
    "TViewModel", 
    "TetxureState", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

### gui.impl.common.browser.Browser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_Browser__backUrl", 
    "_Browser__browser", 
    "_Browser__browserCtrl", 
    "_Browser__browserId", 
    "_Browser__eventManager", 
    "_Browser__initBrowser", 
    "_Browser__loadBrowser", 
    "_Browser__onBrowserAddedHandler", 
    "_Browser__onCreateVebView", 
    "_Browser__onFocus", 
    "_Browser__onJsHostQuery", 
    "_Browser__onLoadEnd", 
    "_Browser__onLoadStart", 
    "_Browser__onLoadingStateChange", 
    "_Browser__onReload", 
    "_Browser__onTextureStateChanged", 
    "_Browser__onTitleChange", 
    "_Browser__onUnfocus", 
    "_Browser__url", 
    "_Browser__webCommandHandler", 
    "_Browser__webHandlersMap", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "backUrl", 
    "browser", 
    "onBrowserObtained", 
    "setBackUrl", 
    "setWaitingMessage", 
    "showLoading", 
    "url"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.common.browser.Browser._Browser__initBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser._Browser__loadBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser._Browser__onBrowserAddedHandler

- Kind: method
- Signature: (self, browserId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser._Browser__onCreateVebView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser._Browser__onFocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser._Browser__onJsHostQuery

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser._Browser__onLoadEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser._Browser__onLoadStart

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser._Browser__onLoadingStateChange

- Kind: method
- Signature: (self, isLoading, allowAutoLoadingScreenChange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser._Browser__onReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser._Browser__onTextureStateChanged

- Kind: method
- Signature: (self, isOk)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser._Browser__onTitleChange

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser._Browser__onUnfocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser.backUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser.browser

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser.setBackUrl

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser.setWaitingMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser.showLoading

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.Browser.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.browser.Browser"
}

### gui.impl.common.browser.BrowserModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "createWebView", 
    "focus", 
    "getBrowserState", 
    "getHttpStatusCode", 
    "getId", 
    "getPageState", 
    "getTexState", 
    "getTitle", 
    "getWaitingMessage", 
    "reload", 
    "setBrowserState", 
    "setHttpStatusCode", 
    "setId", 
    "setPageState", 
    "setTexState", 
    "setTitle", 
    "setWaitingMessage", 
    "unfocus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.common.browser.BrowserModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

### gui.impl.common.browser.BrowserModel.getBrowserState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

### gui.impl.common.browser.BrowserModel.getHttpStatusCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

### gui.impl.common.browser.BrowserModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

### gui.impl.common.browser.BrowserModel.getPageState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

### gui.impl.common.browser.BrowserModel.getTexState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

### gui.impl.common.browser.BrowserModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

### gui.impl.common.browser.BrowserModel.getWaitingMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

### gui.impl.common.browser.BrowserModel.setBrowserState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

### gui.impl.common.browser.BrowserModel.setHttpStatusCode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

### gui.impl.common.browser.BrowserModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

### gui.impl.common.browser.BrowserModel.setPageState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

### gui.impl.common.browser.BrowserModel.setTexState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

### gui.impl.common.browser.BrowserModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

### gui.impl.common.browser.BrowserModel.setWaitingMessage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

### gui.impl.common.browser.BrowserSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "frameworks.wulf.view.view.ViewSettings"
  ]
}

### gui.impl.common.browser.BrowserState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "FORCELOADING", 
    "INITIALIZATION", 
    "LOADED", 
    "LOADING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.common.browser.BrowserViewWebHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BrowserViewWebHandlers__browser", 
    "_BrowserViewWebHandlers__onWebCommandCallback", 
    "_BrowserViewWebHandlers__onWebEventCallback", 
    "_BrowserViewWebHandlers__webCommandHandler", 
    "_BrowserViewWebHandlers__webEventSender", 
    "fini", 
    "handleCommand"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.common.browser.BrowserViewWebHandlers._BrowserViewWebHandlers__onWebCommandCallback

- Kind: method
- Signature: (self, callbackData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserViewWebHandlers"
}

### gui.impl.common.browser.BrowserViewWebHandlers._BrowserViewWebHandlers__onWebEventCallback

- Kind: method
- Signature: (self, callbackData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserViewWebHandlers"
}

### gui.impl.common.browser.BrowserViewWebHandlers.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserViewWebHandlers"
}

### gui.impl.common.browser.BrowserViewWebHandlers.handleCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.BrowserViewWebHandlers"
}

### gui.impl.common.browser.IBrowserController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addFilterHandler", 
    "delBrowser", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "onBrowserAdded", 
    "onBrowserDeleted", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.common.browser.IBrowserController.addFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.IBrowserController"
}

### gui.impl.common.browser.IBrowserController.delBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.IBrowserController"
}

### gui.impl.common.browser.IBrowserController.getAllBrowsers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.IBrowserController"
}

### gui.impl.common.browser.IBrowserController.getBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.IBrowserController"
}

### gui.impl.common.browser.IBrowserController.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.IBrowserController"
}

### gui.impl.common.browser.IBrowserController.removeFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.IBrowserController"
}

### gui.impl.common.browser.PageState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "FAILED", 
    "INITIALIZATION", 
    "LOADED", 
    "LOADING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.common.browser.TetxureState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "FAILED", 
    "INITIALIZATION", 
    "LOADED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.common.browser.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.impl.common.browser.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.ViewFlags"
}

### gui.impl.common.browser.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.impl.common.browser.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

### gui.impl.common.browser.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

### gui.impl.common.browser.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

### gui.impl.common.browser.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

### gui.impl.common.browser.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

### gui.impl.common.browser.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

### gui.impl.common.browser.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

### gui.impl.common.browser.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

### gui.impl.common.browser.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

### gui.impl.common.browser.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

### gui.impl.common.browser.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

### gui.impl.common.browser.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

### gui.impl.common.browser.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

### gui.impl.common.browser.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

### gui.impl.common.browser.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### gui.impl.common.browser.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.browser.ViewSettings"
}

### gui.impl.common.browser.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.browser.ViewSettings"
}

### gui.impl.common.browser.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.browser.ViewSettings"
}

### gui.impl.common.browser.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.browser.ViewSettings"
}

### gui.impl.common.browser.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.browser.ViewSettings"
}

### gui.impl.common.browser.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.browser.ViewSettings"
}

### gui.impl.common.browser._logger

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

### gui.impl.common.browser.adisp_process

- Kind: function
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

- gui.impl.common.browser.BrowserModel — DECLARES_METHOD → gui.impl.common.browser.BrowserModel._initialize (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel — DECLARES_METHOD → gui.impl.common.browser.BrowserModel.getBrowserState (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel — DECLARES_METHOD → gui.impl.common.browser.BrowserModel.getHttpStatusCode (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel — DECLARES_METHOD → gui.impl.common.browser.BrowserModel.getId (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel — DECLARES_METHOD → gui.impl.common.browser.BrowserModel.getPageState (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel — DECLARES_METHOD → gui.impl.common.browser.BrowserModel.getTexState (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel — DECLARES_METHOD → gui.impl.common.browser.BrowserModel.getTitle (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel — DECLARES_METHOD → gui.impl.common.browser.BrowserModel.getWaitingMessage (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel — DECLARES_METHOD → gui.impl.common.browser.BrowserModel.setBrowserState (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel — DECLARES_METHOD → gui.impl.common.browser.BrowserModel.setHttpStatusCode (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel — DECLARES_METHOD → gui.impl.common.browser.BrowserModel.setId (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel — DECLARES_METHOD → gui.impl.common.browser.BrowserModel.setPageState (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel — DECLARES_METHOD → gui.impl.common.browser.BrowserModel.setTexState (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel — DECLARES_METHOD → gui.impl.common.browser.BrowserModel.setTitle (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel — DECLARES_METHOD → gui.impl.common.browser.BrowserModel.setWaitingMessage (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.browser.BrowserSettings — INHERITS → frameworks.wulf.view.view.ViewSettings (Runtime class __bases__)
- gui.impl.common.browser.BrowserState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.common.browser.BrowserViewWebHandlers — DECLARES_METHOD → gui.impl.common.browser.BrowserViewWebHandlers._BrowserViewWebHandlers__onWebCommandCallback (Runtime class dictionary)
- gui.impl.common.browser.BrowserViewWebHandlers — DECLARES_METHOD → gui.impl.common.browser.BrowserViewWebHandlers._BrowserViewWebHandlers__onWebEventCallback (Runtime class dictionary)
- gui.impl.common.browser.BrowserViewWebHandlers — DECLARES_METHOD → gui.impl.common.browser.BrowserViewWebHandlers.fini (Runtime class dictionary)
- gui.impl.common.browser.BrowserViewWebHandlers — DECLARES_METHOD → gui.impl.common.browser.BrowserViewWebHandlers.handleCommand (Runtime class dictionary)
- gui.impl.common.browser.BrowserViewWebHandlers — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser._Browser__initBrowser (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser._Browser__loadBrowser (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser._Browser__onBrowserAddedHandler (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser._Browser__onCreateVebView (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser._Browser__onFocus (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser._Browser__onJsHostQuery (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser._Browser__onLoadEnd (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser._Browser__onLoadStart (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser._Browser__onLoadingStateChange (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser._Browser__onReload (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser._Browser__onTextureStateChanged (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser._Browser__onTitleChange (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser._Browser__onUnfocus (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser._finalize (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser._getEvents (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser.setBackUrl (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser.setWaitingMessage (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_METHOD → gui.impl.common.browser.Browser.showLoading (Runtime class dictionary)
- gui.impl.common.browser.Browser — DECLARES_PROPERTY → gui.impl.common.browser.Browser.backUrl (Runtime property descriptor)
- gui.impl.common.browser.Browser — DECLARES_PROPERTY → gui.impl.common.browser.Browser.browser (Runtime property descriptor)
- gui.impl.common.browser.Browser — DECLARES_PROPERTY → gui.impl.common.browser.Browser.url (Runtime property descriptor)
- gui.impl.common.browser.Browser — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.common.browser.IBrowserController — DECLARES_METHOD → gui.impl.common.browser.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.impl.common.browser.IBrowserController — DECLARES_METHOD → gui.impl.common.browser.IBrowserController.delBrowser (Runtime class dictionary)
- gui.impl.common.browser.IBrowserController — DECLARES_METHOD → gui.impl.common.browser.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.impl.common.browser.IBrowserController — DECLARES_METHOD → gui.impl.common.browser.IBrowserController.getBrowser (Runtime class dictionary)
- gui.impl.common.browser.IBrowserController — DECLARES_METHOD → gui.impl.common.browser.IBrowserController.load (Runtime class dictionary)
- gui.impl.common.browser.IBrowserController — DECLARES_METHOD → gui.impl.common.browser.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.impl.common.browser.IBrowserController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.common.browser.PageState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.common.browser.TetxureState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.common.browser.ViewFlags — DECLARES_METHOD → gui.impl.common.browser.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.common.browser.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.common.browser.ViewImpl — DECLARES_METHOD → gui.impl.common.browser.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl — DECLARES_METHOD → gui.impl.common.browser.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl — DECLARES_METHOD → gui.impl.common.browser.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl — DECLARES_METHOD → gui.impl.common.browser.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl — DECLARES_METHOD → gui.impl.common.browser.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl — DECLARES_METHOD → gui.impl.common.browser.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl — DECLARES_METHOD → gui.impl.common.browser.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl — DECLARES_METHOD → gui.impl.common.browser.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl — DECLARES_METHOD → gui.impl.common.browser.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl — DECLARES_METHOD → gui.impl.common.browser.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl — DECLARES_METHOD → gui.impl.common.browser.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl — DECLARES_METHOD → gui.impl.common.browser.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl — DECLARES_METHOD → gui.impl.common.browser.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl — DECLARES_METHOD → gui.impl.common.browser.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.common.browser.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.common.browser.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.common.browser.ViewSettings — DECLARES_METHOD → gui.impl.common.browser.ViewSettings.clear (Runtime class dictionary)
- gui.impl.common.browser.ViewSettings — DECLARES_PROPERTY → gui.impl.common.browser.ViewSettings.flags (Runtime property descriptor)
- gui.impl.common.browser.ViewSettings — DECLARES_PROPERTY → gui.impl.common.browser.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.common.browser.ViewSettings — DECLARES_PROPERTY → gui.impl.common.browser.ViewSettings.model (Runtime property descriptor)
- gui.impl.common.browser.ViewSettings — DECLARES_PROPERTY → gui.impl.common.browser.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.common.browser.ViewSettings — DECLARES_PROPERTY → gui.impl.common.browser.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.common.browser.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.common.browser — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.common.browser — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.common.browser — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.common.browser — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.common.browser — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:36Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 85 relationships.
