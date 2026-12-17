# WebBrowser runtime API

- Module: WebBrowser
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:53Z
- Symbols: 146
- Resources: 0

## Runtime symbols

### WebBrowser

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BigWorld", 
    "CURSOR_TYPES", 
    "Enum", 
    "Event", 
    "EventListener", 
    "EventManager", 
    "GUI_SETTINGS", 
    "Keys", 
    "LL_KEYS", 
    "LOG_CURRENT_EXCEPTION", 
    "LogSeverity", 
    "Settings", 
    "SoundGroups", 
    "WebBrowser", 
    "WebBrowserManager", 
    "WebExternalCache", 
    "_BROWSER_KEY_LOGGING", 
    "_EXTENDED_LOGGING", 
    "_LOG_SEVERITY_TO_LOG_LEVEL_MAP", 
    "_WEB_CACHE_FOLDER", 
    "_WEB_MANIFEST_KEY", 
    "_WOT_CLIENT_PARAM_NAME", 
    "_WOT_RESOURCE_CUSTOM_SCHEME", 
    "_g_webCache", 
    "_logger", 
    "_webAppLogger", 
    "absolute_import", 
    "destroyExternalCache", 
    "event_dispatcher", 
    "functools", 
    "g_mgr", 
    "getWebCache", 
    "initExternalCache", 
    "logging", 
    "parse", 
    "pauseExternalCache", 
    "weakref", 
    "zip"
  ]
}

### WebBrowser.CURSOR_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "Alias", 
    "Cell", 
    "ColumnResize", 
    "ContextMenu", 
    "Copy", 
    "Cross", 
    "CursorNone", 
    "Custom", 
    "EastPanning", 
    "EastResize", 
    "EastWestResize", 
    "Grab", 
    "Grabbing", 
    "Hand", 
    "Help", 
    "IBeam", 
    "MiddlePanning", 
    "Move", 
    "NoDrop", 
    "NorthEastPanning", 
    "NorthEastResize", 
    "NorthEastSouthWestResize", 
    "NorthPanning", 
    "NorthResize", 
    "NorthSouthResize", 
    "NorthWestPanning", 
    "NorthWestResize", 
    "NorthWestSouthEastResize", 
    "NotAllowed", 
    "Pointer", 
    "Progress", 
    "RowResize", 
    "SouthEastPanning", 
    "SouthEastResize", 
    "SouthPanning", 
    "SouthResize", 
    "SouthWestPanning", 
    "SouthWestResize", 
    "VerticalText", 
    "Wait", 
    "WestPanning", 
    "WestResize", 
    "ZoomIn", 
    "ZoomOut"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### WebBrowser.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### WebBrowser.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.Event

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

### WebBrowser.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.Event", 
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

### WebBrowser.EventListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "clear", 
    "destroy", 
    "isBrowserPlayingAudio", 
    "newNavigation", 
    "onAddConsoleMessage", 
    "onBeginLoadingFrame", 
    "onBrowserLoadingStateChange", 
    "onChangeCursor", 
    "onChangeTitle", 
    "onDocumentReady", 
    "onFailLoadingFrame", 
    "onFilterNavigation", 
    "onFinishLoadingFrame", 
    "onResourceLoadComplete", 
    "onResourceLoadError", 
    "onResourceLoadRequest", 
    "onShowCreatedWebView", 
    "onWhitelistMiss", 
    "ready"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### WebBrowser.EventListener.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.newNavigation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.onAddConsoleMessage

- Kind: method
- Signature: (self, level, message, lineNumber, source, viewId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "level", 
      "message", 
      "lineNumber", 
      "source", 
      "viewId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.onBeginLoadingFrame

- Kind: method
- Signature: (self, frameId, isMainFrame, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "frameId", 
      "isMainFrame", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.onBrowserLoadingStateChange

- Kind: method
- Signature: (self, isLoading)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLoading"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.onChangeCursor

- Kind: method
- Signature: (self, cursorType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cursorType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.onChangeTitle

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "title"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.onDocumentReady

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.onFailLoadingFrame

- Kind: method
- Signature: (self, frameId, isMainFrame, url, errorCode, errorDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "frameId", 
      "isMainFrame", 
      "url", 
      "errorCode", 
      "errorDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.onFilterNavigation

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.onFinishLoadingFrame

- Kind: method
- Signature: (self, frameId, isMainFrame, url, httpStatusCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "frameId", 
      "isMainFrame", 
      "url", 
      "httpStatusCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.onResourceLoadComplete

- Kind: method
- Signature: (self, method, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.onResourceLoadError

- Kind: method
- Signature: (self, method, url, status, statusStr, error, requestHeaders, responseHeaders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "method", 
      "url", 
      "status", 
      "statusStr", 
      "error", 
      "requestHeaders", 
      "responseHeaders"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.onResourceLoadRequest

- Kind: method
- Signature: (self, method, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.onShowCreatedWebView

- Kind: method
- Signature: (self, url, isPopup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "isPopup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.onWhitelistMiss

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isMainFrame", 
      "failedURL", 
      "httpStatusCode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventListener.ready

- Kind: method
- Signature: (self, success)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "success"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.EventManager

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

### WebBrowser.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventManager", 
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

### WebBrowser.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.EventManager"
}

### WebBrowser.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.EventManager", 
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

### WebBrowser.GUI_SETTINGS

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

### WebBrowser.LL_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "VK_ALT", 
    "VK_BACK_SPACE", 
    "VK_CANCEL", 
    "VK_CAPS_LOCK", 
    "VK_CLEAR", 
    "VK_CONTROL", 
    "VK_DELETE", 
    "VK_DOWN", 
    "VK_END", 
    "VK_ENTER", 
    "VK_ESCAPE", 
    "VK_HELP", 
    "VK_HOME", 
    "VK_INSERT", 
    "VK_LEFT", 
    "VK_PAGE_DOWN", 
    "VK_PAGE_UP", 
    "VK_PAUSE", 
    "VK_PRINTSCREEN", 
    "VK_RETURN", 
    "VK_RIGHT", 
    "VK_SHIFT", 
    "VK_SPACE", 
    "VK_TAB", 
    "VK_UP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### WebBrowser.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.LogSeverity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "disable", 
    "error", 
    "info", 
    "verbose", 
    "warning"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### WebBrowser.WebBrowser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "_WebBrowser__getBrowserKeyHandler", 
    "_WebBrowser__isValidTitle", 
    "_WebBrowser__onAudioStatusChanged", 
    "_WebBrowser__onChangeAddressBar", 
    "_WebBrowser__onConsoleMessage", 
    "_WebBrowser__onCursorUpdated", 
    "_WebBrowser__onDestroy", 
    "_WebBrowser__onJsHostQuery", 
    "_WebBrowser__onLoadEnd", 
    "_WebBrowser__onLoadStart", 
    "_WebBrowser__onLoadingStateChange", 
    "_WebBrowser__onReady", 
    "_WebBrowser__onReadyToShowContent", 
    "_WebBrowser__onResized", 
    "_WebBrowser__onTextureStateChanged", 
    "_WebBrowser__onTitleChange", 
    "addFilter", 
    "allowMiddleClick", 
    "allowMouseWheel", 
    "allowRightClick", 
    "baseUrl", 
    "browserAction", 
    "browserDown", 
    "browserFocusOut", 
    "browserMove", 
    "browserUp", 
    "changeTitle", 
    "create", 
    "cursor", 
    "destroy", 
    "executeJavascript", 
    "filterNavigation", 
    "focus", 
    "handleKeyEvent", 
    "hasBrowser", 
    "height", 
    "id", 
    "ignoreAltKey", 
    "ignoreCtrlClick", 
    "ignoreKeyEvents", 
    "ignoreShiftClick", 
    "initializationUrl", 
    "invalidateView", 
    "isAudioPlaying", 
    "isFocused", 
    "isNavigationComplete", 
    "isReady", 
    "isSuccessfulLoad", 
    "navigate", 
    "navigateBack", 
    "navigateForward", 
    "navigateStop", 
    "onBrowserHide", 
    "onBrowserShow", 
    "onResourceLoadRequest", 
    "ready", 
    "refresh", 
    "removeFilter", 
    "sendEvent", 
    "sendMessage", 
    "setAllowAutoLoadingScreen", 
    "setDisabledKeys", 
    "setIsAudioMutable", 
    "skipEscape", 
    "unfocus", 
    "updateInterval", 
    "updateSize", 
    "url", 
    "useSpecialKeys", 
    "width"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### WebBrowser.WebBrowser._WebBrowser__getBrowserKeyHandler

- Kind: method
- Signature: (self, key, isKeyDown, isAltDown, isShiftDown, isCtrlDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "key", 
      "isKeyDown", 
      "isAltDown", 
      "isShiftDown", 
      "isCtrlDown"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser._WebBrowser__isValidTitle

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "title"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser._WebBrowser__onAudioStatusChanged

- Kind: method
- Signature: (self, isPlaying)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPlaying"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser._WebBrowser__onChangeAddressBar

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser._WebBrowser__onConsoleMessage

- Kind: method
- Signature: (self, level, message, lineNumber, source, viewId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "level", 
      "message", 
      "lineNumber", 
      "source", 
      "viewId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser._WebBrowser__onCursorUpdated

- Kind: method
- Signature: (self, cursor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cursor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser._WebBrowser__onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser._WebBrowser__onJsHostQuery

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser._WebBrowser__onLoadEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "url", 
      "isLoaded", 
      "httpStatusCode", 
      "errorDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "", 
      ""
    ], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser._WebBrowser__onLoadStart

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser._WebBrowser__onLoadingStateChange

- Kind: method
- Signature: (self, isLoading)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLoading"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser._WebBrowser__onReady

- Kind: method
- Signature: (self, success)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "success"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser._WebBrowser__onReadyToShowContent

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser._WebBrowser__onResized

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser._WebBrowser__onTextureStateChanged

- Kind: method
- Signature: (self, isOk)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOk"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser._WebBrowser__onTitleChange

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "title"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.addFilter

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.allowMiddleClick

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.allowMouseWheel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.allowRightClick

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.baseUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.browserAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.browserDown

- Kind: method
- Signature: (self, x, y, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "z"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.browserFocusOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.browserMove

- Kind: method
- Signature: (self, x, y, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "z"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.browserUp

- Kind: method
- Signature: (self, x, y, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "z"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.changeTitle

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "title"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.cursor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.executeJavascript

- Kind: method
- Signature: (self, script, frame)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "script", 
      "frame"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.filterNavigation

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.focus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "silent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.hasBrowser

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.height

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.ignoreAltKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.ignoreCtrlClick

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.ignoreKeyEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.ignoreShiftClick

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.initializationUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.invalidateView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.isAudioPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.isNavigationComplete

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.isSuccessfulLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.navigate

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.navigateBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.navigateForward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.navigateStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.onBrowserHide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.onBrowserShow

- Kind: method
- Signature: (self, needRefresh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "needRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.onResourceLoadRequest

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.ready

- Kind: method
- Signature: (self, success)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "success"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.refresh

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.removeFilter

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.sendEvent

- Kind: method
- Signature: (self, webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "webEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.sendMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.setAllowAutoLoadingScreen

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.setDisabledKeys

- Kind: method
- Signature: (self, keys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keys"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.setIsAudioMutable

- Kind: method
- Signature: (self, isAudioMutable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAudioMutable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.skipEscape

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.unfocus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "silent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.updateSize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowser.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.useSpecialKeys

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowser.width

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.WebBrowser"
}

### WebBrowser.WebBrowserManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_WebBrowserManager__muteBackgroundAudio", 
    "_WebBrowserManager__unFocusChanged", 
    "addBrowser", 
    "delBrowser", 
    "first", 
    "getBrowserPlayingAudioCount", 
    "handleKeyEvent", 
    "isBackgroundAudioMuted", 
    "len", 
    "updateGameAudio"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### WebBrowser.WebBrowserManager._WebBrowserManager__muteBackgroundAudio

- Kind: method
- Signature: (self, isMute)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowserManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMute"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowserManager._WebBrowserManager__unFocusChanged

- Kind: method
- Signature: (self, browser, isFocused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowserManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "browser", 
      "isFocused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 972, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowserManager.addBrowser

- Kind: method
- Signature: (self, browser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowserManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 941, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowserManager.delBrowser

- Kind: method
- Signature: (self, browser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowserManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowserManager.first

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.WebBrowserManager"
}

### WebBrowser.WebBrowserManager.getBrowserPlayingAudioCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowserManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowserManager.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowserManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebBrowserManager.len

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.WebBrowserManager"
}

### WebBrowser.WebBrowserManager.updateGameAudio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebBrowserManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebExternalCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_WebExternalCache__checkPrefetchEnd", 
    "_WebExternalCache__closeDownloader", 
    "_WebExternalCache__onManifestLoaded", 
    "_onResourceLoaded", 
    "_onResourceStored", 
    "close", 
    "get", 
    "getRelativeFromAbsolute", 
    "getRelativePath", 
    "load", 
    "loadCustomUrls", 
    "prefetchEnd", 
    "prefetchStart", 
    "rootDirPath", 
    "setPause", 
    "stopWorkers", 
    "update"
  ], 
  "bases": [
    "web.web_external_cache.IWebExternalCache"
  ]
}

### WebBrowser.WebExternalCache._WebExternalCache__checkPrefetchEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebExternalCache._WebExternalCache__closeDownloader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebExternalCache._WebExternalCache__onManifestLoaded

- Kind: method
- Signature: (self, url, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebExternalCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebExternalCache._onResourceLoaded

- Kind: method
- Signature: (self, appName, url, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebExternalCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "appName", 
      "url", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebExternalCache._onResourceStored

- Kind: method
- Signature: (self, url, key, filename, stored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebExternalCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "url", 
      "key", 
      "filename", 
      "stored"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebExternalCache.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebExternalCache.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebExternalCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebExternalCache.getRelativeFromAbsolute

- Kind: method
- Signature: (self, absolute)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebExternalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "absolute"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebExternalCache.getRelativePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebExternalCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebExternalCache.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebExternalCache.loadCustomUrls

- Kind: method
- Signature: (self, urls, appName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebExternalCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "urls", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebExternalCache.prefetchEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebExternalCache.prefetchStart

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebExternalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebExternalCache.rootDirPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebBrowser.WebExternalCache"
}

### WebBrowser.WebExternalCache.setPause

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebExternalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebExternalCache.stopWorkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.WebExternalCache.update

- Kind: method
- Signature: (self, manifest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WebBrowser.WebExternalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "manifest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser._BROWSER_KEY_LOGGING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### WebBrowser._EXTENDED_LOGGING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### WebBrowser._WEB_CACHE_FOLDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### WebBrowser._WEB_MANIFEST_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### WebBrowser._WOT_CLIENT_PARAM_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### WebBrowser._WOT_RESOURCE_CUSTOM_SCHEME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### WebBrowser._g_webCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    {
      "name": "_eventsManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_startTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_storage", 
      "type": "helpers.web.app_storage.ApplicationStorage"
    }, 
    {
      "name": "onDownloadFinished", 
      "type": "Event.Event"
    }, 
    {
      "name": "_downloader", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_downloadedCnt", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_notDownloadedCnt", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_cache", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_prefetchCnt", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_downloadedSize", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_notStoredCnt", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_storedCnt", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "web.cache.web_cache.WebExternalCache"
}

### WebBrowser._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### WebBrowser._webAppLogger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### WebBrowser.destroyExternalCache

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
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.g_mgr

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_WebBrowserManager__browsers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "WebBrowser.WebBrowserManager"
}

### WebBrowser.getWebCache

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
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.initExternalCache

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
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.pauseExternalCache

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WebBrowser.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- WebBrowser.CURSOR_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- WebBrowser.Enum — DECLARES_METHOD → WebBrowser.Enum._convert (Runtime class dictionary)
- WebBrowser.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.clear (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.destroy (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.newNavigation (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.onAddConsoleMessage (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.onBeginLoadingFrame (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.onBrowserLoadingStateChange (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.onChangeCursor (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.onChangeTitle (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.onDocumentReady (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.onFailLoadingFrame (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.onFilterNavigation (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.onFinishLoadingFrame (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.onResourceLoadComplete (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.onResourceLoadError (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.onResourceLoadRequest (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.onShowCreatedWebView (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.onWhitelistMiss (Runtime class dictionary)
- WebBrowser.EventListener — DECLARES_METHOD → WebBrowser.EventListener.ready (Runtime class dictionary)
- WebBrowser.EventListener — INHERITS → __builtin__.object (Runtime class __bases__)
- WebBrowser.EventManager — DECLARES_METHOD → WebBrowser.EventManager.clear (Runtime class dictionary)
- WebBrowser.EventManager — DECLARES_METHOD → WebBrowser.EventManager.register (Runtime class dictionary)
- WebBrowser.EventManager — DECLARES_PROPERTY → WebBrowser.EventManager.hasAnyListener (Runtime property descriptor)
- WebBrowser.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- WebBrowser.Event — DECLARES_METHOD → WebBrowser.Event.clear (Runtime class dictionary)
- WebBrowser.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- WebBrowser.LL_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- WebBrowser.LogSeverity — INHERITS → enum.Enum (Runtime class __bases__)
- WebBrowser.WebBrowserManager — DECLARES_METHOD → WebBrowser.WebBrowserManager._WebBrowserManager__muteBackgroundAudio (Runtime class dictionary)
- WebBrowser.WebBrowserManager — DECLARES_METHOD → WebBrowser.WebBrowserManager._WebBrowserManager__unFocusChanged (Runtime class dictionary)
- WebBrowser.WebBrowserManager — DECLARES_METHOD → WebBrowser.WebBrowserManager.addBrowser (Runtime class dictionary)
- WebBrowser.WebBrowserManager — DECLARES_METHOD → WebBrowser.WebBrowserManager.delBrowser (Runtime class dictionary)
- WebBrowser.WebBrowserManager — DECLARES_METHOD → WebBrowser.WebBrowserManager.getBrowserPlayingAudioCount (Runtime class dictionary)
- WebBrowser.WebBrowserManager — DECLARES_METHOD → WebBrowser.WebBrowserManager.handleKeyEvent (Runtime class dictionary)
- WebBrowser.WebBrowserManager — DECLARES_METHOD → WebBrowser.WebBrowserManager.updateGameAudio (Runtime class dictionary)
- WebBrowser.WebBrowserManager — DECLARES_PROPERTY → WebBrowser.WebBrowserManager.first (Runtime property descriptor)
- WebBrowser.WebBrowserManager — DECLARES_PROPERTY → WebBrowser.WebBrowserManager.len (Runtime property descriptor)
- WebBrowser.WebBrowserManager — INHERITS → __builtin__.object (Runtime class __bases__)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser._WebBrowser__getBrowserKeyHandler (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser._WebBrowser__isValidTitle (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser._WebBrowser__onAudioStatusChanged (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser._WebBrowser__onChangeAddressBar (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser._WebBrowser__onConsoleMessage (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser._WebBrowser__onCursorUpdated (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser._WebBrowser__onDestroy (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser._WebBrowser__onJsHostQuery (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser._WebBrowser__onLoadEnd (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser._WebBrowser__onLoadStart (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser._WebBrowser__onLoadingStateChange (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser._WebBrowser__onReady (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser._WebBrowser__onReadyToShowContent (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser._WebBrowser__onResized (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser._WebBrowser__onTextureStateChanged (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser._WebBrowser__onTitleChange (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.addFilter (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.browserAction (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.browserDown (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.browserFocusOut (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.browserMove (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.browserUp (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.changeTitle (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.create (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.destroy (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.executeJavascript (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.filterNavigation (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.focus (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.handleKeyEvent (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.invalidateView (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.navigate (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.navigateBack (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.navigateForward (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.navigateStop (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.onBrowserHide (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.onBrowserShow (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.onResourceLoadRequest (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.ready (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.refresh (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.removeFilter (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.sendEvent (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.sendMessage (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.setAllowAutoLoadingScreen (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.setDisabledKeys (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.setIsAudioMutable (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.unfocus (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_METHOD → WebBrowser.WebBrowser.updateSize (Runtime class dictionary)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.allowMiddleClick (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.allowMouseWheel (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.allowRightClick (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.baseUrl (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.cursor (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.hasBrowser (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.height (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.id (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.ignoreAltKey (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.ignoreCtrlClick (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.ignoreKeyEvents (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.ignoreShiftClick (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.initializationUrl (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.isAudioPlaying (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.isFocused (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.isNavigationComplete (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.isReady (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.isSuccessfulLoad (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.skipEscape (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.url (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.useSpecialKeys (Runtime property descriptor)
- WebBrowser.WebBrowser — DECLARES_PROPERTY → WebBrowser.WebBrowser.width (Runtime property descriptor)
- WebBrowser.WebBrowser — INHERITS → __builtin__.object (Runtime class __bases__)
- WebBrowser.WebExternalCache — DECLARES_METHOD → WebBrowser.WebExternalCache._WebExternalCache__checkPrefetchEnd (Runtime class dictionary)
- WebBrowser.WebExternalCache — DECLARES_METHOD → WebBrowser.WebExternalCache._WebExternalCache__closeDownloader (Runtime class dictionary)
- WebBrowser.WebExternalCache — DECLARES_METHOD → WebBrowser.WebExternalCache._WebExternalCache__onManifestLoaded (Runtime class dictionary)
- WebBrowser.WebExternalCache — DECLARES_METHOD → WebBrowser.WebExternalCache._onResourceLoaded (Runtime class dictionary)
- WebBrowser.WebExternalCache — DECLARES_METHOD → WebBrowser.WebExternalCache._onResourceStored (Runtime class dictionary)
- WebBrowser.WebExternalCache — DECLARES_METHOD → WebBrowser.WebExternalCache.close (Runtime class dictionary)
- WebBrowser.WebExternalCache — DECLARES_METHOD → WebBrowser.WebExternalCache.get (Runtime class dictionary)
- WebBrowser.WebExternalCache — DECLARES_METHOD → WebBrowser.WebExternalCache.getRelativeFromAbsolute (Runtime class dictionary)
- WebBrowser.WebExternalCache — DECLARES_METHOD → WebBrowser.WebExternalCache.getRelativePath (Runtime class dictionary)
- WebBrowser.WebExternalCache — DECLARES_METHOD → WebBrowser.WebExternalCache.load (Runtime class dictionary)
- WebBrowser.WebExternalCache — DECLARES_METHOD → WebBrowser.WebExternalCache.loadCustomUrls (Runtime class dictionary)
- WebBrowser.WebExternalCache — DECLARES_METHOD → WebBrowser.WebExternalCache.prefetchEnd (Runtime class dictionary)
- WebBrowser.WebExternalCache — DECLARES_METHOD → WebBrowser.WebExternalCache.prefetchStart (Runtime class dictionary)
- WebBrowser.WebExternalCache — DECLARES_METHOD → WebBrowser.WebExternalCache.setPause (Runtime class dictionary)
- WebBrowser.WebExternalCache — DECLARES_METHOD → WebBrowser.WebExternalCache.stopWorkers (Runtime class dictionary)
- WebBrowser.WebExternalCache — DECLARES_METHOD → WebBrowser.WebExternalCache.update (Runtime class dictionary)
- WebBrowser.WebExternalCache — DECLARES_PROPERTY → WebBrowser.WebExternalCache.rootDirPath (Runtime property descriptor)
- WebBrowser.WebExternalCache — INHERITS → web.web_external_cache.IWebExternalCache (Runtime class __bases__)
- WebBrowser.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- WebBrowser — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- WebBrowser — EXPOSES_RUNTIME_INSTANCE → WebBrowser.WebBrowserManager (Instance found in module global namespace)
- WebBrowser — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- WebBrowser — EXPOSES_RUNTIME_INSTANCE → web.cache.web_cache.WebExternalCache (Instance found in module global namespace)
- WebBrowser — IMPORTS → BigWorld (Runtime module namespace reference)
- WebBrowser — IMPORTS → Keys (Runtime module namespace reference)
- WebBrowser — IMPORTS → Settings (Runtime module namespace reference)
- WebBrowser — IMPORTS → SoundGroups (Runtime module namespace reference)
- WebBrowser — IMPORTS → functools (Runtime module namespace reference)
- WebBrowser — IMPORTS → future.moves.urllib.parse (Runtime module namespace reference)
- WebBrowser — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- WebBrowser — IMPORTS → logging (Runtime module namespace reference)
- WebBrowser — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:53Z | runtime_introspection | Read-only REPL inventory: 146 symbols and 143 relationships.
