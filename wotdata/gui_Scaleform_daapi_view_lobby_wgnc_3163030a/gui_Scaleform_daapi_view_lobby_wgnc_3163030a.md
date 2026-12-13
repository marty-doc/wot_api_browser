# gui.Scaleform.daapi.view.lobby.wgnc runtime API

- Module: gui.Scaleform.daapi.view.lobby.wgnc
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:29Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.wgnc

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GroupedViewSettings", 
    "LOG_WARNING", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "ViewSettings", 
    "WGNCDialog", 
    "WGNCPollWindow", 
    "WGNC_ALIASES", 
    "WindowLayer", 
    "_WGNCPackageBusinessHandler", 
    "absolute_import", 
    "app_settings", 
    "events", 
    "g_wgncProvider", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getDAAPIObject", 
    "replaceSettings", 
    "toImmutableSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings.getDAAPIObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings.replaceSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings.toImmutableSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.wgnc.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.ViewSettings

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

### gui.Scaleform.daapi.view.lobby.wgnc.WGNC_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "MODAL_BASIC_WINDOW", 
    "NOT_MODAL_BASIC_WINDOW", 
    "POLL_WINDOW", 
    "SWF_DIALOG", 
    "SWF_POLL_WINDOW", 
    "UI_DIALOG", 
    "UI_POLL_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.WindowLayer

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

### gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_WGNCPackageBusinessHandler__showBasicWindow", 
    "_WGNCPackageBusinessHandler__showPollWindow"
  ], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler._WGNCPackageBusinessHandler__showBasicWindow

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler._WGNCPackageBusinessHandler__showPollWindow

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.wgnc.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.wgnc.getViewSettings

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

- gui.Scaleform.daapi.view.lobby.wgnc.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNC_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler._WGNCPackageBusinessHandler__showBasicWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler._WGNCPackageBusinessHandler__showPollWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc — IMPORTS → gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.wgnc — IMPORTS → gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.wgnc — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.wgnc — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.wgnc — IMPORTS → gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:29Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 32 relationships.
