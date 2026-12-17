# gui.impl.backport.backport_context_menu runtime API

- Module: gui.impl.backport.backport_context_menu
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:56Z
- Symbols: 105
- Resources: 0

## Runtime symbols

### gui.impl.backport.backport_context_menu

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BackportContextMenuWindow", 
    "IAppLoader", 
    "Window", 
    "WindowFlags", 
    "WindowSettings", 
    "_ContextMenuData", 
    "_logger", 
    "absolute_import", 
    "createContextMenuData", 
    "dependency", 
    "logging", 
    "namedtuple"
  ]
}

### gui.impl.backport.backport_context_menu.BackportContextMenuWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.backport.backport_context_menu.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.BackportContextMenuWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.BackportContextMenuWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.backport.backport_context_menu.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "_Window__attachToContent", 
    "_Window__attachToDecorator", 
    "_Window__detachFromContent", 
    "_Window__detachFromDecorator", 
    "_Window__em", 
    "_Window__isFocused", 
    "_Window__isReady", 
    "_Window__isShown", 
    "_Window__onContentStatusChanged", 
    "_Window__onDecoratorStatusChanged", 
    "_Window__showingStatus", 
    "_Window__windowStatus", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cPositionChanged", 
    "_cReady", 
    "_cResized", 
    "_cShowingStatusChanged", 
    "_cWindowStatusChanged", 
    "_finalize", 
    "_getDecoratorViewModel", 
    "_initialize", 
    "_onContentReady", 
    "_onContentReleased", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onFocus", 
    "_onHidden", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "canBeClosed", 
    "checkWindowFlags", 
    "content", 
    "decorator", 
    "destroy", 
    "getName", 
    "globalPosition", 
    "hide", 
    "isFocused", 
    "isHidden", 
    "isModal", 
    "isReady", 
    "layer", 
    "load", 
    "modalityFlag", 
    "onFocusChanged", 
    "onPositionChanged", 
    "onReady", 
    "onShowingStatusChanged", 
    "onSizeChanged", 
    "onStatusChanged", 
    "parent", 
    "position", 
    "reload", 
    "resetLayer", 
    "setContent", 
    "setDecorator", 
    "setLayer", 
    "setParent", 
    "show", 
    "showingStatus", 
    "size", 
    "stateFlag", 
    "tryFocus", 
    "typeFlag", 
    "uniqueID", 
    "windowFlags", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### gui.impl.backport.backport_context_menu.Window._Window__attachToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._Window__attachToDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._Window__detachFromContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._Window__detachFromDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._Window__onContentStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._Window__onDecoratorStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._cPositionChanged

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._cResized

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._cWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._getDecoratorViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._onContentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._onContentReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.checkWindowFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.Window.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.Window.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.globalPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.Window.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.Window.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.isModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.Window.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.Window.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.modalityFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.Window.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.Window.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.Window.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.resetLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.setContent

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.setDecorator

- Kind: method
- Signature: (self, decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "decorator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.setLayer

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.setParent

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focus"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.Window.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.Window.stateFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.Window.tryFocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.Window.typeFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.Window.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.Window.windowFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.Window.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.backport.backport_context_menu.WindowSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_WindowSettings__proxy", 
    "areaID", 
    "clear", 
    "content", 
    "decorator", 
    "flags", 
    "layer", 
    "name", 
    "ownerViewID", 
    "parent", 
    "proxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.backport.backport_context_menu.WindowSettings.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

### gui.impl.backport.backport_context_menu.WindowSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.WindowSettings.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

### gui.impl.backport.backport_context_menu.WindowSettings.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

### gui.impl.backport.backport_context_menu.WindowSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

### gui.impl.backport.backport_context_menu.WindowSettings.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

### gui.impl.backport.backport_context_menu.WindowSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

### gui.impl.backport.backport_context_menu.WindowSettings.ownerViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

### gui.impl.backport.backport_context_menu.WindowSettings.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

### gui.impl.backport.backport_context_menu.WindowSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

### gui.impl.backport.backport_context_menu._ContextMenuData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ContextMenuData(type, args)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.backport.backport_context_menu._ContextMenuData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu._ContextMenuData", 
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

### gui.impl.backport.backport_context_menu._ContextMenuData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ContextMenuData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu._ContextMenuData", 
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

### gui.impl.backport.backport_context_menu._ContextMenuData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ContextMenuData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_context_menu._ContextMenuData", 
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

### gui.impl.backport.backport_context_menu._ContextMenuData.args

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu._ContextMenuData"
}

### gui.impl.backport.backport_context_menu._ContextMenuData.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu._ContextMenuData"
}

### gui.impl.backport.backport_context_menu._logger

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

### gui.impl.backport.backport_context_menu.createContextMenuData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "contextMenuType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_context_menu.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.backport.backport_context_menu.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.backport.backport_context_menu.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.backport.backport_context_menu.BackportContextMenuWindow._finalize (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.backport.backport_context_menu.BackportContextMenuWindow._initialize (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.BackportContextMenuWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.fini (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.init (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_context_menu.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.backport.backport_context_menu.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.backport.backport_context_menu.WindowSettings — DECLARES_METHOD → gui.impl.backport.backport_context_menu.WindowSettings.clear (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.WindowSettings — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.WindowSettings.areaID (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.WindowSettings.content (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.WindowSettings.decorator (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.WindowSettings.flags (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.WindowSettings.layer (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.WindowSettings.name (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.WindowSettings.ownerViewID (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.WindowSettings.parent (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.WindowSettings.proxy (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._Window__attachToContent (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._Window__detachFromContent (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._cFini (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._cFocusChanged (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._cInit (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._cPositionChanged (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._cReady (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._cResized (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._finalize (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._initialize (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._onContentReady (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._onContentReleased (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._onDecoratorReady (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._onDecoratorReleased (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._onFocus (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._onHidden (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._onReady (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._onShown (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window._swapShowingStates (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window.canBeClosed (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window.checkWindowFlags (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window.destroy (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window.getName (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window.hide (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window.isHidden (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window.isModal (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window.load (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window.reload (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window.resetLayer (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window.setContent (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window.setDecorator (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window.setLayer (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window.setParent (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window.show (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_METHOD → gui.impl.backport.backport_context_menu.Window.tryFocus (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.Window.content (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.Window.decorator (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.Window.globalPosition (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.Window.isFocused (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.Window.isReady (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.Window.layer (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.Window.modalityFlag (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.Window.parent (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.Window.position (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.Window.showingStatus (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.Window.size (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.Window.stateFlag (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.Window.typeFlag (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.Window.uniqueID (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.Window.windowFlags (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu.Window.windowStatus (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.backport.backport_context_menu._ContextMenuData — DECLARES_METHOD → gui.impl.backport.backport_context_menu._ContextMenuData._asdict (Runtime class dictionary)
- gui.impl.backport.backport_context_menu._ContextMenuData — DECLARES_METHOD → gui.impl.backport.backport_context_menu._ContextMenuData._make (Runtime class dictionary)
- gui.impl.backport.backport_context_menu._ContextMenuData — DECLARES_METHOD → gui.impl.backport.backport_context_menu._ContextMenuData._replace (Runtime class dictionary)
- gui.impl.backport.backport_context_menu._ContextMenuData — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu._ContextMenuData.args (Runtime property descriptor)
- gui.impl.backport.backport_context_menu._ContextMenuData — DECLARES_PROPERTY → gui.impl.backport.backport_context_menu._ContextMenuData.type (Runtime property descriptor)
- gui.impl.backport.backport_context_menu._ContextMenuData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.backport.backport_context_menu — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.backport.backport_context_menu — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.backport.backport_context_menu — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:56Z | runtime_introspection | Read-only REPL inventory: 105 symbols and 104 relationships.
