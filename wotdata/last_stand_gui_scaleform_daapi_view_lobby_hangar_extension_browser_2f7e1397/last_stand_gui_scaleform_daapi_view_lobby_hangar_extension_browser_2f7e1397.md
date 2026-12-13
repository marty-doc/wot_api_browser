# last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser runtime API

- Module: last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:33Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ABOUT_GAME_MODE_ENTER", 
    "ABOUT_GAME_MODE_EXIT", 
    "ExtensionBrowser", 
    "WebViewTransparent", 
    "absolute_import", 
    "playSound"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.ABOUT_GAME_MODE_ENTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.ABOUT_GAME_MODE_EXIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.ExtensionBrowser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_dispose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebViewTransparent"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.ExtensionBrowser._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.ExtensionBrowser"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_dispose", 
    "_needToBeDisposed", 
    "_populate", 
    "onEscapePress", 
    "setParentWindow"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebView"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent._needToBeDisposed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent.onEscapePress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent.setParentWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.playSound

- Kind: function
- Signature: (eventName)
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

- last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.ExtensionBrowser — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.ExtensionBrowser._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.ExtensionBrowser — INHERITS → gui.Scaleform.daapi.view.lobby.shared.web_view.WebViewTransparent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent._needToBeDisposed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent.onEscapePress (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent.setParentWindow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.extension_browser.WebViewTransparent — INHERITS → gui.Scaleform.daapi.view.lobby.shared.web_view.WebView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:33Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 8 relationships.
