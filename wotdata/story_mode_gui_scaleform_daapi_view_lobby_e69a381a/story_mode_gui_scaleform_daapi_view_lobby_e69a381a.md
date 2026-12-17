# story_mode.gui.scaleform.daapi.view.lobby runtime API

- Module: story_mode.gui.scaleform.daapi.view.lobby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:19Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### story_mode.gui.scaleform.daapi.view.lobby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BattleResultsWindow", 
    "EVENT_BUS_SCOPE", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "StoryModePackageBusinessHandler", 
    "StoryModeWebViewTransparent", 
    "VIEW_ALIAS", 
    "ViewSettings", 
    "WindowLayer", 
    "absolute_import", 
    "app_settings", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getSwfExtensionUrl", 
    "getViewSettings", 
    "header", 
    "outro_video"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.BattleResultsWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.impl.mixins.DestroyWindowOnDisconnectMixin", 
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.EVENT_BUS_SCOPE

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

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "alias", 
      "name", 
      "parent"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "parent"
    ], 
    "code_flags": 16463, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.StoryModePackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebViewTransparent"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/web_view.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/web_view.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### story_mode.gui.scaleform.daapi.view.lobby.getBusinessHandlers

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
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/lobby/__init__.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.getContextMenuHandlers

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
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/lobby/__init__.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.getSwfExtensionUrl

- Kind: function
- Signature: (extension, swf)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extension", 
      "swf"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/__init__.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.getViewSettings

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
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/lobby/__init__.py", 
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

- story_mode.gui.scaleform.daapi.view.lobby.BattleResultsWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.BattleResultsWindow — INHERITS → story_mode.gui.impl.mixins.DestroyWindowOnDisconnectMixin (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.fini (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.getScope (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.init (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadView (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.setApp (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.StoryModePackageBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent._dispose (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent._populate (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent — INHERITS → gui.Scaleform.daapi.view.lobby.shared.web_view.WebViewTransparent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.lobby — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.lobby — IMPORTS → story_mode.gui.scaleform.daapi.view.lobby.header (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.lobby — IMPORTS → story_mode.gui.scaleform.daapi.view.lobby.outro_video (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:19Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 31 relationships.
