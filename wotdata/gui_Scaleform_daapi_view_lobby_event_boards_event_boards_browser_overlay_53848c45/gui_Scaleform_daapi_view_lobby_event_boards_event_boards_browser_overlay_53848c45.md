# gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay runtime API

- Module: gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:00Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BrowserInViewComponent", 
    "EventBoardsBrowserOverlay", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BrowserInViewComponent__loadBrowser", 
    "_BrowserInViewComponent__showBrowser", 
    "_onRegisterFlashComponent", 
    "browserCtrl", 
    "setUrl", 
    "viewSize"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BrowserInViewComponentMeta.BrowserInViewComponentMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent._BrowserInViewComponent__loadBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent._BrowserInViewComponent__showBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent.setUrl

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent.viewSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.EventBoardsBrowserOverlay

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "setOpener"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.event_boards.browser_in_view_component.BrowserInViewComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.EventBoardsBrowserOverlay.setOpener

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.EventBoardsBrowserOverlay"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent._BrowserInViewComponent__loadBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent._BrowserInViewComponent__showBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent.setUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent.viewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.BrowserInViewComponent — INHERITS → gui.Scaleform.daapi.view.meta.BrowserInViewComponentMeta.BrowserInViewComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.EventBoardsBrowserOverlay — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.EventBoardsBrowserOverlay.setOpener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay.EventBoardsBrowserOverlay — INHERITS → gui.Scaleform.daapi.view.lobby.event_boards.browser_in_view_component.BrowserInViewComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:00Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
