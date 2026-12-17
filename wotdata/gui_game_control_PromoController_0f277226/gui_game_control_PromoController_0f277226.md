# gui.game_control.PromoController runtime API

- Module: gui.game_control.PromoController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:43Z
- Symbols: 298
- Resources: 0

## Runtime symbols

### gui.game_control.PromoController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "BattlePassWebApi", 
    "BigWorld", 
    "BlueprintsConvertSaleWebApi", 
    "BrowserEvent", 
    "BrowserView", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "EventManager", 
    "GUI_SETTINGS", 
    "GuiImplViewLoadParams", 
    "IBrowserController", 
    "IEventsNotificationsController", 
    "IGuiLoader", 
    "ILobbyContext", 
    "ILoginManager", 
    "IPromoController", 
    "IPromoLogger", 
    "ISettingsCore", 
    "IWebController", 
    "PersonalExchangeRatesDiscountsWebApi", 
    "PlatformWebApi", 
    "PromoController", 
    "PromoGetTeaserRequestCtx", 
    "PromoGetUnreadCountRequestCtx", 
    "PromoLogActions", 
    "PromoLogSourceType", 
    "PromoLogSubjectType", 
    "PromoSendTeaserShownRequestCtx", 
    "PromoWebApi", 
    "R", 
    "RankedBattlesWebApi", 
    "RequestWebApi", 
    "ScopeTemplates", 
    "ShopWebApi", 
    "SocialWebApi", 
    "URLMacros", 
    "VehiclesWebApi", 
    "_PromoData", 
    "_logger", 
    "_showBrowserView", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "events", 
    "findFirst", 
    "g_eventBus", 
    "gc_constants", 
    "isPlayerAccount", 
    "isPopupsWindowsOpenDisabled", 
    "logging", 
    "makeSettings", 
    "namedtuple", 
    "sf_lobby", 
    "showHangar", 
    "sound_web_api", 
    "typing", 
    "ui_web_api", 
    "url_formatters", 
    "webApiCollection"
  ]
}

### gui.game_control.PromoController.BattlePassWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BattlePassWebApi__battlePass", 
    "_BattlePassWebApi__getTankmenScreenID", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "finishBattlePassPurchase", 
    "getHandlers", 
    "handleGetInfo", 
    "handleShowView", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### gui.game_control.PromoController.BattlePassWebApi._BattlePassWebApi__getTankmenScreenID

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BattlePassWebApi", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/battle_pass/__init__.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.BattlePassWebApi.finishBattlePassPurchase

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BattlePassWebApi", 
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

### gui.game_control.PromoController.BattlePassWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BattlePassWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.BattlePassWebApi.handleGetInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BattlePassWebApi", 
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

### gui.game_control.PromoController.BattlePassWebApi.handleShowView

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BattlePassWebApi", 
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

### gui.game_control.PromoController.BlueprintsConvertSaleWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_eventsCache", 
    "_itemsCache", 
    "_lobbyContext", 
    "doExchangeBlueprints", 
    "getBlueprintBalance", 
    "getBlueprintExchangeCategories", 
    "getBlueprintOfferByCategory", 
    "getExchangeEndTime", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.PromoController.BlueprintsConvertSaleWebApi.doExchangeBlueprints

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BlueprintsConvertSaleWebApi", 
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

### gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getBlueprintBalance

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BlueprintsConvertSaleWebApi", 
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

### gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getBlueprintExchangeCategories

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BlueprintsConvertSaleWebApi", 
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

### gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getBlueprintOfferByCategory

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BlueprintsConvertSaleWebApi", 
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

### gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getExchangeEndTime

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BlueprintsConvertSaleWebApi", 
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

### gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BlueprintsConvertSaleWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.BrowserEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "BROWSER_CREATED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.game_control.PromoController.BrowserView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BrowserView__appLoader", 
    "_BrowserView__closedByUser", 
    "_BrowserView__forceClosed", 
    "_BrowserView__initSoundSpace", 
    "_BrowserView__onBrowserObtained", 
    "_BrowserView__onClose", 
    "_BrowserView__savedBackAlpha", 
    "_BrowserView__settings", 
    "_BrowserView__setupBrowser", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "onCloseView"
  ], 
  "bases": [
    "gui.impl.common.browser.Browser"
  ]
}

### gui.game_control.PromoController.BrowserView._BrowserView__initSoundSpace

- Kind: method
- Signature: (cls, soundSpaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BrowserView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "soundSpaceID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.BrowserView._BrowserView__onBrowserObtained

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BrowserView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.BrowserView._BrowserView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.BrowserView._BrowserView__setupBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.BrowserView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.BrowserView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.PromoController.BrowserView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.PromoController.BrowserView.onCloseView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.EVENT_BUS_SCOPE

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

### gui.game_control.PromoController.Event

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

### gui.game_control.PromoController.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.Event", 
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

### gui.game_control.PromoController.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.PromoController.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.EventManager"
}

### gui.game_control.PromoController.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.GUI_SETTINGS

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

### gui.game_control.PromoController.GuiImplViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### gui.game_control.PromoController.GuiImplViewLoadParams.scope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.GuiImplViewLoadParams"
}

### gui.game_control.PromoController.GuiImplViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.GuiImplViewLoadParams"
}

### gui.game_control.PromoController.GuiImplViewLoadParams.viewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.GuiImplViewLoadParams"
}

### gui.game_control.PromoController.IBrowserController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.game_control.PromoController.IBrowserController.addFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IBrowserController.delBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IBrowserController.getAllBrowsers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IBrowserController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IBrowserController.getBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IBrowserController.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IBrowserController", 
  "signature_details": {
    "arg_count": 17, 
    "argument_names": [
      "self", 
      "url", 
      "title", 
      "showActionBtn", 
      "showWaiting", 
      "browserID", 
      "isAsync", 
      "browserSize", 
      "isDefault", 
      "callback", 
      "showCloseBtn", 
      "useBrowserWindow", 
      "isModal", 
      "showCreateWaiting", 
      "handlers", 
      "showBrowserCallback", 
      "isSolidBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True", 
      "True", 
      "", 
      "False", 
      "", 
      "True", 
      "", 
      "False", 
      "True", 
      "False", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IBrowserController.removeFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IEventsNotificationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getEventsNotifications", 
    "onEventNotificationsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.PromoController.IEventsNotificationsController.getEventsNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IEventsNotificationsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IGuiLoader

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

### gui.game_control.PromoController.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

### gui.game_control.PromoController.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IGuiLoader", 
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

### gui.game_control.PromoController.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

### gui.game_control.PromoController.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IGuiLoader", 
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

### gui.game_control.PromoController.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

### gui.game_control.PromoController.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

### gui.game_control.PromoController.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

### gui.game_control.PromoController.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

### gui.game_control.PromoController.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

### gui.game_control.PromoController.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

### gui.game_control.PromoController.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

### gui.game_control.PromoController.ILobbyContext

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

### gui.game_control.PromoController.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

### gui.game_control.PromoController.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

### gui.game_control.PromoController.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILobbyContext", 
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

### gui.game_control.PromoController.ILoginManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.PromoController.ILoginManager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loginStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "email", 
      "password", 
      "serverName", 
      "isSocialToken2Login", 
      "rememberUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "login", 
      "token2", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "socialNetworkName", 
      "serverName", 
      "rememberUser", 
      "isRegistration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

### gui.game_control.PromoController.ILoginManager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

### gui.game_control.PromoController.ILoginManager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

### gui.game_control.PromoController.ILoginManager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ILoginManager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IPromoController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onNewTeaserReceived", 
    "onPromoCountChanged", 
    "onTeaserClosed", 
    "onTeaserShown", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.PromoController.IPromoController.getPromoCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IPromoController.getUrlWithAuthParams

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IPromoController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IPromoController.isPromoOpen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IPromoController"
}

### gui.game_control.PromoController.IPromoController.isTeaserOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IPromoController.setNewTeaserData

- Kind: method
- Signature: (self, teaserData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teaserData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IPromoController.setUnreadPromoCount

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IPromoController.showFieldPost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IPromoController.showLastTeaserPromo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IPromoController.showPromo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IPromoController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "url", 
      "closeCallback", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IPromoController.subscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presentCb"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IPromoController.unsubscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presentCb"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IPromoLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fini", 
    "getLoggingFuture", 
    "logAction", 
    "logTeaserAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.PromoController.IPromoLogger.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IPromoLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/promo.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IPromoLogger.getLoggingFuture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IPromoLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teaserData"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/promo.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.PromoController.IPromoLogger.logAction

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IPromoLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/promo.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.PromoController.IPromoLogger.logTeaserAction

- Kind: method
- Signature: (self, teaserData, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IPromoLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teaserData"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/promo.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.PromoController.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### gui.game_control.PromoController.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

### gui.game_control.PromoController.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

### gui.game_control.PromoController.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

### gui.game_control.PromoController.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

### gui.game_control.PromoController.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

### gui.game_control.PromoController.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.PromoController.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IWebController"
}

### gui.game_control.PromoController.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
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
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EXCHNAGE_RATES_MAPPING", 
    "_PersonalExchangeRatesDiscountsWebApi__exchangeRatesProvider", 
    "_PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict", 
    "calculateCreditsToGoldExchange", 
    "calculateGoldToCreditsExchange", 
    "getHandlers", 
    "getPersonalDiscounts", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict

- Kind: method
- Signature: (discount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "discount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/exchange/__init__.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi", 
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

### gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi", 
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

### gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi", 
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

### gui.game_control.PromoController.PlatformWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PlatformWebApi__getApi", 
    "_PlatformWebApi__loginManager", 
    "_PlatformWebApi__mapping", 
    "getHandlers", 
    "getType", 
    "isConnected", 
    "isInited", 
    "isOverlayEnabled", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.PromoController.PlatformWebApi._PlatformWebApi__getApi

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PlatformWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/platform/__init__.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PlatformWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PlatformWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PlatformWebApi.getType

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PlatformWebApi", 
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

### gui.game_control.PromoController.PlatformWebApi.isConnected

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PlatformWebApi", 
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

### gui.game_control.PromoController.PlatformWebApi.isInited

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PlatformWebApi", 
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

### gui.game_control.PromoController.PlatformWebApi.isOverlayEnabled

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PlatformWebApi", 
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

### gui.game_control.PromoController.PromoController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "_PromoController__addAuthParams", 
    "_PromoController__addSteamParams", 
    "_PromoController__browserCtrl", 
    "_PromoController__clearWatcher", 
    "_PromoController__handleBrowserCreated", 
    "_PromoController__lobbyContext", 
    "_PromoController__logger", 
    "_PromoController__loginManager", 
    "_PromoController__needToGetTeasersInfo", 
    "_PromoController__notificationsCtrl", 
    "_PromoController__onEventNotification", 
    "_PromoController__onPromoClosed", 
    "_PromoController__onTeaserClosed", 
    "_PromoController__onTeaserShown", 
    "_PromoController__processPromo", 
    "_PromoController__registerAndShowPromoBrowser", 
    "_PromoController__registerLoadingCallback", 
    "_PromoController__requestPromoCount", 
    "_PromoController__settingsCore", 
    "_PromoController__showBrowserView", 
    "_PromoController__showTeaser", 
    "_PromoController__stop", 
    "_PromoController__tryToShowTeaser", 
    "_PromoController__updatePromoCount", 
    "_PromoController__updateTeaserData", 
    "_PromoController__updateWebBrgData", 
    "_PromoController__webController", 
    "app", 
    "checkIntervalInBattles", 
    "fini", 
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IPromoController"
  ]
}

### gui.game_control.PromoController.PromoController._PromoController__addAuthParams

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.PromoController.PromoController._PromoController__addSteamParams

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController._PromoController__clearWatcher

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController._PromoController__handleBrowserCreated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController._PromoController__needToGetTeasersInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController._PromoController__onEventNotification

- Kind: method
- Signature: (self, added, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "added", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController._PromoController__onPromoClosed

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.PromoController.PromoController._PromoController__onTeaserClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byUser"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController._PromoController__onTeaserShown

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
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

### gui.game_control.PromoController.PromoController._PromoController__processPromo

- Kind: method
- Signature: (self, promos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "promos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController._PromoController__registerAndShowPromoBrowser

- Kind: method
- Signature: (self, url, closeCallback, loadingCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "url", 
      "closeCallback", 
      "loadingCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController._PromoController__registerLoadingCallback

- Kind: method
- Signature: (self, url, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController._PromoController__requestPromoCount

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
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

### gui.game_control.PromoController.PromoController._PromoController__showBrowserView

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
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

### gui.game_control.PromoController.PromoController._PromoController__showTeaser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController._PromoController__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController._PromoController__tryToShowTeaser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController._PromoController__updatePromoCount

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController._PromoController__updateTeaserData

- Kind: method
- Signature: (self, teaserData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teaserData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController._PromoController__updateWebBrgData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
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

### gui.game_control.PromoController.PromoController.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.PromoController"
}

### gui.game_control.PromoController.PromoController.checkIntervalInBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.PromoController"
}

### gui.game_control.PromoController.PromoController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController.getPromoCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController.getUrlWithAuthParams

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.PromoController.PromoController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController.isPromoOpen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.PromoController"
}

### gui.game_control.PromoController.PromoController.isTeaserOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController.setNewTeaserData

- Kind: method
- Signature: (self, teaserData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teaserData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController.setUnreadPromoCount

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController.showFieldPost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController.showLastTeaserPromo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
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

### gui.game_control.PromoController.PromoController.showPromo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "url", 
      "closeCallback", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController.subscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presentCb"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoController.unsubscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presentCb"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/PromoController.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoGetTeaserRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getAdditionalData", 
    "getDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx"
  ]
}

### gui.game_control.PromoController.PromoGetTeaserRequestCtx.getAdditionalData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoGetTeaserRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoGetTeaserRequestCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoGetTeaserRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoGetTeaserRequestCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoGetTeaserRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoGetUnreadCountRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getCount", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx"
  ]
}

### gui.game_control.PromoController.PromoGetUnreadCountRequestCtx.getCount

- Kind: method
- Signature: (response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoGetUnreadCountRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoGetUnreadCountRequestCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoGetUnreadCountRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLOSED_BY_USER", 
    "GET_MOST_IMPORTANT", 
    "KILLED_BY_SYSTEM", 
    "OPEN_FROM_MENU", 
    "OPEN_FROM_TEASER", 
    "OPEN_IN_OLD", 
    "RECEIVED_WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.PromoController.PromoLogSourceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTER_BATTLE", 
    "FIRST_LOGIN", 
    "PRMP", 
    "SSE", 
    "WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.PromoController.PromoLogSubjectType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "INDEX", 
    "PROMO_SCREEN", 
    "PROMO_SCREEN_OR_INDEX", 
    "TEASER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.PromoController.PromoSendTeaserShownRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getPromoID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx"
  ]
}

### gui.game_control.PromoController.PromoSendTeaserShownRequestCtx.getPromoID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoSendTeaserShownRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoSendTeaserShownRequestCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoSendTeaserShownRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_promoCtrl", 
    "getHandlers", 
    "promoCount", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.PromoController.PromoWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.PromoWebApi.promoCount

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.PromoWebApi", 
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

### gui.game_control.PromoController.RankedBattlesWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_RankedBattlesWebApi__eventsCache", 
    "_RankedBattlesWebApi__getRankedSeasonDossier", 
    "_RankedBattlesWebApi__itemsCache", 
    "_RankedBattlesWebApi__rankedController", 
    "closeBrowser", 
    "getGamemodeState", 
    "getHandlers", 
    "getPlatformQuestsInfo", 
    "getSeasonsStats", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.ranked.OpenRankedPagesMixin"
  ]
}

### gui.game_control.PromoController.RankedBattlesWebApi._RankedBattlesWebApi__getRankedSeasonDossier

- Kind: method
- Signature: (self, seasonKey, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.RankedBattlesWebApi", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seasonKey", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ranked_battles/__init__.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.RankedBattlesWebApi.closeBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.RankedBattlesWebApi", 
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

### gui.game_control.PromoController.RankedBattlesWebApi.getGamemodeState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.RankedBattlesWebApi", 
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

### gui.game_control.PromoController.RankedBattlesWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.RankedBattlesWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.RankedBattlesWebApi.getPlatformQuestsInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.RankedBattlesWebApi", 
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

### gui.game_control.PromoController.RankedBattlesWebApi.getSeasonsStats

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.RankedBattlesWebApi", 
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

### gui.game_control.PromoController.RequestWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.request.access_token.AccessTokenWebApiMixin", 
    "web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin", 
    "web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin", 
    "web.web_client_api.request.settings.SettingsWebApiMixin", 
    "web.web_client_api.request.spa_id.SpaIdWebApiMixin", 
    "web.web_client_api.request.wgni_token.WgniTokenWebApiMixin"
  ]
}

### gui.game_control.PromoController.RequestWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.RequestWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.ShopWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.shop.actions.ActionsWebApiMixin", 
    "web.web_client_api.shop.stats.BalanceWebApiMixin", 
    "web.web_client_api.shop.stock.ItemsWebApiMixin", 
    "web.web_client_api.shop.trade.TradeWebApiMixin", 
    "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin", 
    "web.web_client_api.shop.boosters.BoostersInfoWebApiMixin", 
    "web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin", 
    "web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin", 
    "web.web_client_api.shop.common.SettingsWebApiMixin"
  ]
}

### gui.game_control.PromoController.ShopWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.ShopWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.SocialWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "friendsStatus", 
    "getHandlers", 
    "getPlayerInfo", 
    "isPlayerOnline", 
    "lobbyContext", 
    "usersStorage", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.PromoController.SocialWebApi.friendsStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.SocialWebApi", 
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

### gui.game_control.PromoController.SocialWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.SocialWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.SocialWebApi.getPlayerInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.SocialWebApi", 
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

### gui.game_control.PromoController.SocialWebApi.isPlayerOnline

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.SocialWebApi", 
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

### gui.game_control.PromoController.URLMacros

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.game_control.PromoController.URLMacros._getUserMacrosName

- Kind: method
- Signature: (self, macros)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "macros"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.URLMacros._replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.URLMacros", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.PromoController.URLMacros.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.URLMacros", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.URLMacros.hasMarcos

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.URLMacros.parse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.URLMacros", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.PromoController.VehiclesWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehiclesWebApi__getAvgDamageShells", 
    "_VehiclesWebApi__getPiercingPowerShells", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "dismountVehicleEnhancement", 
    "getHandlers", 
    "itemsCache", 
    "setVehicleEnhancement", 
    "vehicleInfo", 
    "vehicleParams", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema", 
    "web.web_client_api.shop.stock.ItemsWebApiMixin"
  ]
}

### gui.game_control.PromoController.VehiclesWebApi._VehiclesWebApi__getAvgDamageShells

- Kind: method
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.VehiclesWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/vehicles/__init__.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.VehiclesWebApi._VehiclesWebApi__getPiercingPowerShells

- Kind: method
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.VehiclesWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/vehicles/__init__.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.VehiclesWebApi.dismountVehicleEnhancement

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.VehiclesWebApi", 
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

### gui.game_control.PromoController.VehiclesWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.VehiclesWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.VehiclesWebApi.setVehicleEnhancement

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.VehiclesWebApi", 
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

### gui.game_control.PromoController.VehiclesWebApi.vehicleInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.VehiclesWebApi", 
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

### gui.game_control.PromoController.VehiclesWebApi.vehicleParams

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController.VehiclesWebApi", 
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

### gui.game_control.PromoController._PromoData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_PromoData(url, closeCallback, source)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "closeCallback", 
    "source", 
    "url"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.PromoController._PromoData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController._PromoData", 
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

### gui.game_control.PromoController._PromoData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _PromoData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController._PromoData", 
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

### gui.game_control.PromoController._PromoData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _PromoData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.PromoController._PromoData", 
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

### gui.game_control.PromoController._PromoData.closeCallback

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController._PromoData"
}

### gui.game_control.PromoController._PromoData.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController._PromoData"
}

### gui.game_control.PromoController._PromoData.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController._PromoData"
}

### gui.game_control.PromoController._logger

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

### gui.game_control.PromoController._showBrowserView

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

### gui.game_control.PromoController.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.adisp_process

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

### gui.game_control.PromoController.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.isPlayerAccount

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.isPopupsWindowsOpenDisabled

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
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.makeSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 11, 
    "argument_names": [
      "url", 
      "webHandlers", 
      "isClosable", 
      "useSpecialKeys", 
      "allowRightClick", 
      "viewFlags", 
      "restoreBackground", 
      "waitingMessageID", 
      "disabledKeys", 
      "soundSpaceID", 
      "returnClb"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False", 
      "False", 
      "False", 
      "4128", 
      "False", 
      "0", 
      "<default:__builtin__.tuple>", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.namedtuple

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

### gui.game_control.PromoController.sf_lobby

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

### gui.game_control.PromoController.showHangar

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
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.PromoController.webApiCollection

- Kind: function
- Signature: (*apiProviders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.PromoController.BattlePassWebApi — DECLARES_METHOD → gui.game_control.PromoController.BattlePassWebApi._BattlePassWebApi__getTankmenScreenID (Runtime class dictionary)
- gui.game_control.PromoController.BattlePassWebApi — DECLARES_METHOD → gui.game_control.PromoController.BattlePassWebApi.finishBattlePassPurchase (Runtime class dictionary)
- gui.game_control.PromoController.BattlePassWebApi — DECLARES_METHOD → gui.game_control.PromoController.BattlePassWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.BattlePassWebApi — DECLARES_METHOD → gui.game_control.PromoController.BattlePassWebApi.handleGetInfo (Runtime class dictionary)
- gui.game_control.PromoController.BattlePassWebApi — DECLARES_METHOD → gui.game_control.PromoController.BattlePassWebApi.handleShowView (Runtime class dictionary)
- gui.game_control.PromoController.BattlePassWebApi — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- gui.game_control.PromoController.BlueprintsConvertSaleWebApi — DECLARES_METHOD → gui.game_control.PromoController.BlueprintsConvertSaleWebApi.doExchangeBlueprints (Runtime class dictionary)
- gui.game_control.PromoController.BlueprintsConvertSaleWebApi — DECLARES_METHOD → gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getBlueprintBalance (Runtime class dictionary)
- gui.game_control.PromoController.BlueprintsConvertSaleWebApi — DECLARES_METHOD → gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getBlueprintExchangeCategories (Runtime class dictionary)
- gui.game_control.PromoController.BlueprintsConvertSaleWebApi — DECLARES_METHOD → gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getBlueprintOfferByCategory (Runtime class dictionary)
- gui.game_control.PromoController.BlueprintsConvertSaleWebApi — DECLARES_METHOD → gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getExchangeEndTime (Runtime class dictionary)
- gui.game_control.PromoController.BlueprintsConvertSaleWebApi — DECLARES_METHOD → gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.BlueprintsConvertSaleWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.BrowserEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.game_control.PromoController.BrowserView — DECLARES_METHOD → gui.game_control.PromoController.BrowserView._BrowserView__initSoundSpace (Runtime class dictionary)
- gui.game_control.PromoController.BrowserView — DECLARES_METHOD → gui.game_control.PromoController.BrowserView._BrowserView__onBrowserObtained (Runtime class dictionary)
- gui.game_control.PromoController.BrowserView — DECLARES_METHOD → gui.game_control.PromoController.BrowserView._BrowserView__onClose (Runtime class dictionary)
- gui.game_control.PromoController.BrowserView — DECLARES_METHOD → gui.game_control.PromoController.BrowserView._BrowserView__setupBrowser (Runtime class dictionary)
- gui.game_control.PromoController.BrowserView — DECLARES_METHOD → gui.game_control.PromoController.BrowserView._finalize (Runtime class dictionary)
- gui.game_control.PromoController.BrowserView — DECLARES_METHOD → gui.game_control.PromoController.BrowserView._initialize (Runtime class dictionary)
- gui.game_control.PromoController.BrowserView — DECLARES_METHOD → gui.game_control.PromoController.BrowserView._onLoading (Runtime class dictionary)
- gui.game_control.PromoController.BrowserView — DECLARES_METHOD → gui.game_control.PromoController.BrowserView.onCloseView (Runtime class dictionary)
- gui.game_control.PromoController.BrowserView — INHERITS → gui.impl.common.browser.Browser (Runtime class __bases__)
- gui.game_control.PromoController.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.EventManager — DECLARES_METHOD → gui.game_control.PromoController.EventManager.clear (Runtime class dictionary)
- gui.game_control.PromoController.EventManager — DECLARES_METHOD → gui.game_control.PromoController.EventManager.register (Runtime class dictionary)
- gui.game_control.PromoController.EventManager — DECLARES_PROPERTY → gui.game_control.PromoController.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.PromoController.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.Event — DECLARES_METHOD → gui.game_control.PromoController.Event.clear (Runtime class dictionary)
- gui.game_control.PromoController.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.game_control.PromoController.GuiImplViewLoadParams — DECLARES_PROPERTY → gui.game_control.PromoController.GuiImplViewLoadParams.scope (Runtime property descriptor)
- gui.game_control.PromoController.GuiImplViewLoadParams — DECLARES_PROPERTY → gui.game_control.PromoController.GuiImplViewLoadParams.uiImpl (Runtime property descriptor)
- gui.game_control.PromoController.GuiImplViewLoadParams — DECLARES_PROPERTY → gui.game_control.PromoController.GuiImplViewLoadParams.viewClass (Runtime property descriptor)
- gui.game_control.PromoController.GuiImplViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.game_control.PromoController.IBrowserController — DECLARES_METHOD → gui.game_control.PromoController.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.game_control.PromoController.IBrowserController — DECLARES_METHOD → gui.game_control.PromoController.IBrowserController.delBrowser (Runtime class dictionary)
- gui.game_control.PromoController.IBrowserController — DECLARES_METHOD → gui.game_control.PromoController.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.game_control.PromoController.IBrowserController — DECLARES_METHOD → gui.game_control.PromoController.IBrowserController.getBrowser (Runtime class dictionary)
- gui.game_control.PromoController.IBrowserController — DECLARES_METHOD → gui.game_control.PromoController.IBrowserController.load (Runtime class dictionary)
- gui.game_control.PromoController.IBrowserController — DECLARES_METHOD → gui.game_control.PromoController.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.game_control.PromoController.IBrowserController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.PromoController.IEventsNotificationsController — DECLARES_METHOD → gui.game_control.PromoController.IEventsNotificationsController.getEventsNotifications (Runtime class dictionary)
- gui.game_control.PromoController.IEventsNotificationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.PromoController.IGuiLoader — DECLARES_METHOD → gui.game_control.PromoController.IGuiLoader.fini (Runtime class dictionary)
- gui.game_control.PromoController.IGuiLoader — DECLARES_METHOD → gui.game_control.PromoController.IGuiLoader.init (Runtime class dictionary)
- gui.game_control.PromoController.IGuiLoader — DECLARES_PROPERTY → gui.game_control.PromoController.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader — DECLARES_PROPERTY → gui.game_control.PromoController.IGuiLoader.formatters (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader — DECLARES_PROPERTY → gui.game_control.PromoController.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader — DECLARES_PROPERTY → gui.game_control.PromoController.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader — DECLARES_PROPERTY → gui.game_control.PromoController.IGuiLoader.scale (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader — DECLARES_PROPERTY → gui.game_control.PromoController.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader — DECLARES_PROPERTY → gui.game_control.PromoController.IGuiLoader.tutorial (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader — DECLARES_PROPERTY → gui.game_control.PromoController.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader — DECLARES_PROPERTY → gui.game_control.PromoController.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_METHOD → gui.game_control.PromoController.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext — DECLARES_PROPERTY → gui.game_control.PromoController.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.PromoController.ILobbyContext — DECLARES_PROPERTY → gui.game_control.PromoController.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.PromoController.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.fini (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.getPreference (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.init (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.stopWgc (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_METHOD → gui.game_control.PromoController.ILoginManager.writePreferences (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager — DECLARES_PROPERTY → gui.game_control.PromoController.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.game_control.PromoController.ILoginManager — DECLARES_PROPERTY → gui.game_control.PromoController.ILoginManager.servers (Runtime property descriptor)
- gui.game_control.PromoController.ILoginManager — DECLARES_PROPERTY → gui.game_control.PromoController.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.game_control.PromoController.ILoginManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.IPromoController — DECLARES_METHOD → gui.game_control.PromoController.IPromoController.getPromoCount (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController — DECLARES_METHOD → gui.game_control.PromoController.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController — DECLARES_METHOD → gui.game_control.PromoController.IPromoController.isActive (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController — DECLARES_METHOD → gui.game_control.PromoController.IPromoController.isTeaserOpen (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController — DECLARES_METHOD → gui.game_control.PromoController.IPromoController.setNewTeaserData (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController — DECLARES_METHOD → gui.game_control.PromoController.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController — DECLARES_METHOD → gui.game_control.PromoController.IPromoController.showFieldPost (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController — DECLARES_METHOD → gui.game_control.PromoController.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController — DECLARES_METHOD → gui.game_control.PromoController.IPromoController.showPromo (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController — DECLARES_METHOD → gui.game_control.PromoController.IPromoController.subscribePresenter (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController — DECLARES_METHOD → gui.game_control.PromoController.IPromoController.unsubscribePresenter (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController — DECLARES_PROPERTY → gui.game_control.PromoController.IPromoController.isPromoOpen (Runtime property descriptor)
- gui.game_control.PromoController.IPromoController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.PromoController.IPromoLogger — DECLARES_METHOD → gui.game_control.PromoController.IPromoLogger.fini (Runtime class dictionary)
- gui.game_control.PromoController.IPromoLogger — DECLARES_METHOD → gui.game_control.PromoController.IPromoLogger.getLoggingFuture (Runtime class dictionary)
- gui.game_control.PromoController.IPromoLogger — DECLARES_METHOD → gui.game_control.PromoController.IPromoLogger.logAction (Runtime class dictionary)
- gui.game_control.PromoController.IPromoLogger — DECLARES_METHOD → gui.game_control.PromoController.IPromoLogger.logTeaserAction (Runtime class dictionary)
- gui.game_control.PromoController.IPromoLogger — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.ISettingsCore — DECLARES_METHOD → gui.game_control.PromoController.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore — DECLARES_METHOD → gui.game_control.PromoController.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore — DECLARES_METHOD → gui.game_control.PromoController.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore — DECLARES_METHOD → gui.game_control.PromoController.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore — DECLARES_METHOD → gui.game_control.PromoController.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore — DECLARES_METHOD → gui.game_control.PromoController.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore — DECLARES_METHOD → gui.game_control.PromoController.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore — DECLARES_METHOD → gui.game_control.PromoController.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore — DECLARES_METHOD → gui.game_control.PromoController.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore — DECLARES_METHOD → gui.game_control.PromoController.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore — DECLARES_METHOD → gui.game_control.PromoController.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore — DECLARES_METHOD → gui.game_control.PromoController.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore — DECLARES_METHOD → gui.game_control.PromoController.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore — DECLARES_METHOD → gui.game_control.PromoController.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore — DECLARES_METHOD → gui.game_control.PromoController.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore — DECLARES_METHOD → gui.game_control.PromoController.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore — DECLARES_PROPERTY → gui.game_control.PromoController.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.PromoController.ISettingsCore — DECLARES_PROPERTY → gui.game_control.PromoController.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.PromoController.ISettingsCore — DECLARES_PROPERTY → gui.game_control.PromoController.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.PromoController.ISettingsCore — DECLARES_PROPERTY → gui.game_control.PromoController.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.PromoController.ISettingsCore — DECLARES_PROPERTY → gui.game_control.PromoController.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.PromoController.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.addListener (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.changeState (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.fini (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.getAccountProfile (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.getClanCommonData (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.getClanDbID (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.getClanDossier (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.getLimits (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.getStateID (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.getWebRequester (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.init (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.invalidate (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.isAvailable (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.isEnabled (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.isLoggedOn (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.login (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.onStateUpdated (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.removeListener (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.requestUsers (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.resyncLogin (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.sendRequest (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.start (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.stop (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_METHOD → gui.game_control.PromoController.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.game_control.PromoController.IWebController — DECLARES_PROPERTY → gui.game_control.PromoController.IWebController.isStarted (Runtime property descriptor)
- gui.game_control.PromoController.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict (Runtime class dictionary)
- gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange (Runtime class dictionary)
- gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange (Runtime class dictionary)
- gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts (Runtime class dictionary)
- gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.PlatformWebApi — DECLARES_METHOD → gui.game_control.PromoController.PlatformWebApi._PlatformWebApi__getApi (Runtime class dictionary)
- gui.game_control.PromoController.PlatformWebApi — DECLARES_METHOD → gui.game_control.PromoController.PlatformWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.PlatformWebApi — DECLARES_METHOD → gui.game_control.PromoController.PlatformWebApi.getType (Runtime class dictionary)
- gui.game_control.PromoController.PlatformWebApi — DECLARES_METHOD → gui.game_control.PromoController.PlatformWebApi.isConnected (Runtime class dictionary)
- gui.game_control.PromoController.PlatformWebApi — DECLARES_METHOD → gui.game_control.PromoController.PlatformWebApi.isInited (Runtime class dictionary)
- gui.game_control.PromoController.PlatformWebApi — DECLARES_METHOD → gui.game_control.PromoController.PlatformWebApi.isOverlayEnabled (Runtime class dictionary)
- gui.game_control.PromoController.PlatformWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__addAuthParams (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__addSteamParams (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__clearWatcher (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__handleBrowserCreated (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__needToGetTeasersInfo (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__onEventNotification (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__onPromoClosed (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__onTeaserClosed (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__onTeaserShown (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__processPromo (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__registerAndShowPromoBrowser (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__registerLoadingCallback (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__requestPromoCount (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__showBrowserView (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__showTeaser (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__stop (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__tryToShowTeaser (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__updatePromoCount (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__updateTeaserData (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController._PromoController__updateWebBrgData (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController.fini (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController.getPromoCount (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController.getUrlWithAuthParams (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController.isActive (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController.isTeaserOpen (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController.onDisconnected (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController.onLobbyInited (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController.setNewTeaserData (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController.setUnreadPromoCount (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController.showFieldPost (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController.showLastTeaserPromo (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController.showPromo (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController.subscribePresenter (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_METHOD → gui.game_control.PromoController.PromoController.unsubscribePresenter (Runtime class dictionary)
- gui.game_control.PromoController.PromoController — DECLARES_PROPERTY → gui.game_control.PromoController.PromoController.app (Runtime property descriptor)
- gui.game_control.PromoController.PromoController — DECLARES_PROPERTY → gui.game_control.PromoController.PromoController.checkIntervalInBattles (Runtime property descriptor)
- gui.game_control.PromoController.PromoController — DECLARES_PROPERTY → gui.game_control.PromoController.PromoController.isPromoOpen (Runtime property descriptor)
- gui.game_control.PromoController.PromoController — INHERITS → skeletons.gui.game_control.IPromoController (Runtime class __bases__)
- gui.game_control.PromoController.PromoGetTeaserRequestCtx — DECLARES_METHOD → gui.game_control.PromoController.PromoGetTeaserRequestCtx.getAdditionalData (Runtime class dictionary)
- gui.game_control.PromoController.PromoGetTeaserRequestCtx — DECLARES_METHOD → gui.game_control.PromoController.PromoGetTeaserRequestCtx.getDataObj (Runtime class dictionary)
- gui.game_control.PromoController.PromoGetTeaserRequestCtx — DECLARES_METHOD → gui.game_control.PromoController.PromoGetTeaserRequestCtx.getRequestType (Runtime class dictionary)
- gui.game_control.PromoController.PromoGetTeaserRequestCtx — INHERITS → gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx (Runtime class __bases__)
- gui.game_control.PromoController.PromoGetUnreadCountRequestCtx — DECLARES_METHOD → gui.game_control.PromoController.PromoGetUnreadCountRequestCtx.getCount (Runtime class dictionary)
- gui.game_control.PromoController.PromoGetUnreadCountRequestCtx — DECLARES_METHOD → gui.game_control.PromoController.PromoGetUnreadCountRequestCtx.getRequestType (Runtime class dictionary)
- gui.game_control.PromoController.PromoGetUnreadCountRequestCtx — INHERITS → gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx (Runtime class __bases__)
- gui.game_control.PromoController.PromoLogActions — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.PromoController.PromoLogSourceType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.PromoController.PromoLogSubjectType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.PromoController.PromoSendTeaserShownRequestCtx — DECLARES_METHOD → gui.game_control.PromoController.PromoSendTeaserShownRequestCtx.getPromoID (Runtime class dictionary)
- gui.game_control.PromoController.PromoSendTeaserShownRequestCtx — DECLARES_METHOD → gui.game_control.PromoController.PromoSendTeaserShownRequestCtx.getRequestType (Runtime class dictionary)
- gui.game_control.PromoController.PromoSendTeaserShownRequestCtx — INHERITS → gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx (Runtime class __bases__)
- gui.game_control.PromoController.PromoWebApi — DECLARES_METHOD → gui.game_control.PromoController.PromoWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.PromoWebApi — DECLARES_METHOD → gui.game_control.PromoController.PromoWebApi.promoCount (Runtime class dictionary)
- gui.game_control.PromoController.PromoWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.RankedBattlesWebApi — DECLARES_METHOD → gui.game_control.PromoController.RankedBattlesWebApi._RankedBattlesWebApi__getRankedSeasonDossier (Runtime class dictionary)
- gui.game_control.PromoController.RankedBattlesWebApi — DECLARES_METHOD → gui.game_control.PromoController.RankedBattlesWebApi.closeBrowser (Runtime class dictionary)
- gui.game_control.PromoController.RankedBattlesWebApi — DECLARES_METHOD → gui.game_control.PromoController.RankedBattlesWebApi.getGamemodeState (Runtime class dictionary)
- gui.game_control.PromoController.RankedBattlesWebApi — DECLARES_METHOD → gui.game_control.PromoController.RankedBattlesWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.RankedBattlesWebApi — DECLARES_METHOD → gui.game_control.PromoController.RankedBattlesWebApi.getPlatformQuestsInfo (Runtime class dictionary)
- gui.game_control.PromoController.RankedBattlesWebApi — DECLARES_METHOD → gui.game_control.PromoController.RankedBattlesWebApi.getSeasonsStats (Runtime class dictionary)
- gui.game_control.PromoController.RankedBattlesWebApi — INHERITS → web.web_client_api.ui.ranked.OpenRankedPagesMixin (Runtime class __bases__)
- gui.game_control.PromoController.RequestWebApi — DECLARES_METHOD → gui.game_control.PromoController.RequestWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.RequestWebApi — INHERITS → web.web_client_api.request.access_token.AccessTokenWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.RequestWebApi — INHERITS → web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.RequestWebApi — INHERITS → web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.RequestWebApi — INHERITS → web.web_client_api.request.settings.SettingsWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.RequestWebApi — INHERITS → web.web_client_api.request.spa_id.SpaIdWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.RequestWebApi — INHERITS → web.web_client_api.request.wgni_token.WgniTokenWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi — DECLARES_METHOD → gui.game_control.PromoController.ShopWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.ShopWebApi — INHERITS → web.web_client_api.shop.actions.ActionsWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi — INHERITS → web.web_client_api.shop.boosters.BoostersInfoWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi — INHERITS → web.web_client_api.shop.common.SettingsWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi — INHERITS → web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi — INHERITS → web.web_client_api.shop.stats.BalanceWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi — INHERITS → web.web_client_api.shop.stock.ItemsWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi — INHERITS → web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi — INHERITS → web.web_client_api.shop.trade.TradeWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi — INHERITS → web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.SocialWebApi — DECLARES_METHOD → gui.game_control.PromoController.SocialWebApi.friendsStatus (Runtime class dictionary)
- gui.game_control.PromoController.SocialWebApi — DECLARES_METHOD → gui.game_control.PromoController.SocialWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.SocialWebApi — DECLARES_METHOD → gui.game_control.PromoController.SocialWebApi.getPlayerInfo (Runtime class dictionary)
- gui.game_control.PromoController.SocialWebApi — DECLARES_METHOD → gui.game_control.PromoController.SocialWebApi.isPlayerOnline (Runtime class dictionary)
- gui.game_control.PromoController.SocialWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.URLMacros — DECLARES_METHOD → gui.game_control.PromoController.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.game_control.PromoController.URLMacros — DECLARES_METHOD → gui.game_control.PromoController.URLMacros._replace (Runtime class dictionary)
- gui.game_control.PromoController.URLMacros — DECLARES_METHOD → gui.game_control.PromoController.URLMacros.clear (Runtime class dictionary)
- gui.game_control.PromoController.URLMacros — DECLARES_METHOD → gui.game_control.PromoController.URLMacros.hasMarcos (Runtime class dictionary)
- gui.game_control.PromoController.URLMacros — DECLARES_METHOD → gui.game_control.PromoController.URLMacros.parse (Runtime class dictionary)
- gui.game_control.PromoController.URLMacros — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.VehiclesWebApi — DECLARES_METHOD → gui.game_control.PromoController.VehiclesWebApi._VehiclesWebApi__getAvgDamageShells (Runtime class dictionary)
- gui.game_control.PromoController.VehiclesWebApi — DECLARES_METHOD → gui.game_control.PromoController.VehiclesWebApi._VehiclesWebApi__getPiercingPowerShells (Runtime class dictionary)
- gui.game_control.PromoController.VehiclesWebApi — DECLARES_METHOD → gui.game_control.PromoController.VehiclesWebApi.dismountVehicleEnhancement (Runtime class dictionary)
- gui.game_control.PromoController.VehiclesWebApi — DECLARES_METHOD → gui.game_control.PromoController.VehiclesWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.VehiclesWebApi — DECLARES_METHOD → gui.game_control.PromoController.VehiclesWebApi.setVehicleEnhancement (Runtime class dictionary)
- gui.game_control.PromoController.VehiclesWebApi — DECLARES_METHOD → gui.game_control.PromoController.VehiclesWebApi.vehicleInfo (Runtime class dictionary)
- gui.game_control.PromoController.VehiclesWebApi — DECLARES_METHOD → gui.game_control.PromoController.VehiclesWebApi.vehicleParams (Runtime class dictionary)
- gui.game_control.PromoController.VehiclesWebApi — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- gui.game_control.PromoController.VehiclesWebApi — INHERITS → web.web_client_api.shop.stock.ItemsWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController._PromoData — DECLARES_METHOD → gui.game_control.PromoController._PromoData._asdict (Runtime class dictionary)
- gui.game_control.PromoController._PromoData — DECLARES_METHOD → gui.game_control.PromoController._PromoData._make (Runtime class dictionary)
- gui.game_control.PromoController._PromoData — DECLARES_METHOD → gui.game_control.PromoController._PromoData._replace (Runtime class dictionary)
- gui.game_control.PromoController._PromoData — DECLARES_PROPERTY → gui.game_control.PromoController._PromoData.closeCallback (Runtime property descriptor)
- gui.game_control.PromoController._PromoData — DECLARES_PROPERTY → gui.game_control.PromoController._PromoData.source (Runtime property descriptor)
- gui.game_control.PromoController._PromoData — DECLARES_PROPERTY → gui.game_control.PromoController._PromoData.url (Runtime property descriptor)
- gui.game_control.PromoController._PromoData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.PromoController.sf_lobby — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.game_control.PromoController — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.PromoController — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.game_control.PromoController — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.PromoController — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.game_control.PromoController — IMPORTS → gui.game_control.gc_constants (Runtime module namespace reference)
- gui.game_control.PromoController — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.game_control.PromoController — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.PromoController — IMPORTS → helpers.http.url_formatters (Runtime module namespace reference)
- gui.game_control.PromoController — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.PromoController — IMPORTS → typing (Runtime module namespace reference)
- gui.game_control.PromoController — IMPORTS → web.web_client_api.sound (Runtime module namespace reference)
- gui.game_control.PromoController — IMPORTS → web.web_client_api.ui (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:43Z | runtime_introspection | Read-only REPL inventory: 298 symbols and 311 relationships.
