# gui.impl.lobby.mapbox.mapbox_info_overlay runtime API

- Module: gui.impl.lobby.mapbox.mapbox_info_overlay
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:00Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mapbox.mapbox_info_overlay

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MapBoxInfoOverlay", 
    "WebView", 
    "getMapboxViewSoundSpace"
  ]
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.MapBoxInfoOverlay

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebView"
  ]
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_WebView__browserCtrl", 
    "_WebView__handleBrowserClose", 
    "_WebView__loadBrowser", 
    "_WebView__loadBrowserAS", 
    "_WebView__showBrowser", 
    "_WebView__updateSkipEscape", 
    "_dispose", 
    "_getUrl", 
    "_onError", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "_refresh", 
    "getBackUrl", 
    "getBrowser", 
    "onCloseBtnClick", 
    "onEscapePress", 
    "onFocusChange", 
    "viewSize", 
    "webHandlers", 
    "webHandlersReplacements"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta"
  ]
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._WebView__handleBrowserClose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._WebView__loadBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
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

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._WebView__loadBrowserAS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._WebView__showBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._WebView__updateSkipEscape

- Kind: method
- Signature: (self, skipEscape)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skipEscape"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._getUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._onError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView.getBackUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView.getBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView.onCloseBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView.onEscapePress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView.onFocusChange

- Kind: method
- Signature: (self, hasFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasFocus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView.viewSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView.webHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.WebView.webHandlersReplacements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_info_overlay.WebView"
}

### gui.impl.lobby.mapbox.mapbox_info_overlay.getMapboxViewSoundSpace

- Kind: function
- Signature: (enterEvent=, exitEvent=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "enterEvent", 
      "exitEvent"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/sound.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.mapbox.mapbox_info_overlay.MapBoxInfoOverlay — INHERITS → gui.Scaleform.daapi.view.lobby.shared.web_view.WebView (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._WebView__handleBrowserClose (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._WebView__loadBrowser (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._WebView__loadBrowserAS (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._WebView__showBrowser (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._WebView__updateSkipEscape (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._dispose (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._getUrl (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._onError (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._onRegisterFlashComponent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._onUnregisterFlashComponent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._populate (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView._refresh (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView.getBackUrl (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView.getBrowser (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView.onCloseBtnClick (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView.onEscapePress (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView.onFocusChange (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView.viewSize (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView.webHandlers (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_info_overlay.WebView.webHandlersReplacements (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_info_overlay.WebView — INHERITS → gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:00Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 22 relationships.
