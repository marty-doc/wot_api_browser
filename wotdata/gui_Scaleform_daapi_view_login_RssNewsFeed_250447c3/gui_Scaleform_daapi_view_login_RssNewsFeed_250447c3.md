# gui.Scaleform.daapi.view.login.RssNewsFeed runtime API

- Module: gui.Scaleform.daapi.view.login.RssNewsFeed
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:33Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.login.RssNewsFeed

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "GUI_SETTINGS", 
    "IBrowserController", 
    "IExternalLinksController", 
    "ResMgr", 
    "RssNewsFeed", 
    "RssNewsFeedMeta", 
    "URLMacros", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "logging", 
    "uuid"
  ]
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.GUI_SETTINGS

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

### gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController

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

### gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.addFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.delBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.getAllBrowsers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.getBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.removeFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "externalAllowed", 
    "getURL", 
    "open"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController.externalAllowed

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController.getURL

- Kind: method
- Signature: (self, name, params, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController.open

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "DESCRIPTION_CUT_LENGTH", 
    "DESCRIPTION_MAX_LENGTH", 
    "DESCRIPTION_TAIL", 
    "SHOW_NEWS_COUNT", 
    "UPDATE_INTERVAL", 
    "_RssNewsFeed__clearCallback", 
    "_RssNewsFeed__getRssUrl", 
    "_RssNewsFeed__onRssFeedReceived", 
    "_RssNewsFeed__prepareData", 
    "_RssNewsFeed__requestFeed", 
    "_RssNewsFeed__updateCallback", 
    "_dispose", 
    "_populate", 
    "externalBrowser", 
    "getFeed", 
    "internalBrowser", 
    "openBrowser"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RssNewsFeedMeta.RssNewsFeedMeta"
  ]
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__clearCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__getRssUrl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__onRssFeedReceived

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__prepareData

- Kind: method
- Signature: (self, entryData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__requestFeed

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__updateCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed.getFeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed.openBrowser

- Kind: method
- Signature: (self, linkToOpen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_updateFeedS", 
    "openBrowser"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta.as_updateFeedS

- Kind: method
- Signature: (self, feed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta.openBrowser

- Kind: method
- Signature: (self, linkToOpen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros._getUserMacrosName

- Kind: method
- Signature: (self, macros)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros._replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros.hasMarcos

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros.parse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed._logger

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

### gui.Scaleform.daapi.view.login.RssNewsFeed.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.adisp_process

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

- gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.delBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.getBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController.externalAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController.getURL (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController.open (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta.as_updateFeedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta.openBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__clearCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__getRssUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__onRssFeedReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__prepareData (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__requestFeed (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__updateCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed.getFeed (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed.openBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed — INHERITS → gui.Scaleform.daapi.view.meta.RssNewsFeedMeta.RssNewsFeedMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros.hasMarcos (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros — DECLARES_METHOD → gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros.parse (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.RssNewsFeed — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.login.RssNewsFeed — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.login.RssNewsFeed — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.RssNewsFeed — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.RssNewsFeed — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.RssNewsFeed — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.RssNewsFeed — IMPORTS → uuid (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:33Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 38 relationships.
