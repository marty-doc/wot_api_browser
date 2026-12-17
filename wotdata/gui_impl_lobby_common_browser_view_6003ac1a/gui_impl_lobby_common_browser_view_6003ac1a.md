# gui.impl.lobby.common.browser_view runtime API

- Module: gui.impl.lobby.common.browser_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:19Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### gui.impl.lobby.common.browser_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BROWSER_VIEW_SOUND_SPACES", 
    "Browser", 
    "BrowserSettings", 
    "BrowserView", 
    "BrowserViewModel", 
    "BrowserViewSettings", 
    "IAppLoader", 
    "R", 
    "ViewFlags", 
    "backport", 
    "dependency", 
    "makeSettings", 
    "typing", 
    "webApiCollection"
  ]
}

### gui.impl.lobby.common.browser_view.Browser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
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

### gui.impl.lobby.common.browser_view.Browser._Browser__initBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser._Browser__loadBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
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

### gui.impl.lobby.common.browser_view.Browser._Browser__onBrowserAddedHandler

- Kind: method
- Signature: (self, browserId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser._Browser__onCreateVebView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser._Browser__onFocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser._Browser__onJsHostQuery

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser._Browser__onLoadEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "isLoaded", 
      "httpStatusCode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser._Browser__onLoadStart

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser._Browser__onLoadingStateChange

- Kind: method
- Signature: (self, isLoading, allowAutoLoadingScreenChange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLoading", 
      "allowAutoLoadingScreenChange"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser._Browser__onReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser._Browser__onTextureStateChanged

- Kind: method
- Signature: (self, isOk)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOk"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser._Browser__onTitleChange

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "title"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser._Browser__onUnfocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser.backUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.browser_view.Browser"
}

### gui.impl.lobby.common.browser_view.Browser.browser

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.browser_view.Browser"
}

### gui.impl.lobby.common.browser_view.Browser.setBackUrl

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser.setWaitingMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser.showLoading

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.Browser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "show"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/browser.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.Browser.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.browser_view.Browser"
}

### gui.impl.lobby.common.browser_view.BrowserSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### gui.impl.lobby.common.browser_view.BrowserView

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

### gui.impl.lobby.common.browser_view.BrowserView._BrowserView__initSoundSpace

- Kind: method
- Signature: (cls, soundSpaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserView", 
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

### gui.impl.lobby.common.browser_view.BrowserView._BrowserView__onBrowserObtained

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserView", 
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

### gui.impl.lobby.common.browser_view.BrowserView._BrowserView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserView", 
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

### gui.impl.lobby.common.browser_view.BrowserView._BrowserView__setupBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserView", 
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

### gui.impl.lobby.common.browser_view.BrowserView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserView", 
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

### gui.impl.lobby.common.browser_view.BrowserView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserView", 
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

### gui.impl.lobby.common.browser_view.BrowserView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserView", 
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

### gui.impl.lobby.common.browser_view.BrowserView.onCloseView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserView", 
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

### gui.impl.lobby.common.browser_view.BrowserViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initialize", 
    "getIsClosable", 
    "onClose", 
    "setIsClosable"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.browser_model.BrowserModel"
  ]
}

### gui.impl.lobby.common.browser_view.BrowserViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/browser_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.BrowserViewModel.getIsClosable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/browser_view_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.BrowserViewModel.setIsClosable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/browser_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.BrowserViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BrowserViewSettings(url, webHandlers, isClosable, useSpecialKeys, allowRightClick, viewFlags, restoreBackground, waitingMessageID, disabledKeys, soundSpaceID, returnClb)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "allowRightClick", 
    "disabledKeys", 
    "isClosable", 
    "restoreBackground", 
    "returnClb", 
    "soundSpaceID", 
    "url", 
    "useSpecialKeys", 
    "viewFlags", 
    "waitingMessageID", 
    "webHandlers"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.common.browser_view.BrowserViewSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewSettings", 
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

### gui.impl.lobby.common.browser_view.BrowserViewSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BrowserViewSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewSettings", 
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

### gui.impl.lobby.common.browser_view.BrowserViewSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BrowserViewSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewSettings", 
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

### gui.impl.lobby.common.browser_view.BrowserViewSettings.allowRightClick

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewSettings"
}

### gui.impl.lobby.common.browser_view.BrowserViewSettings.disabledKeys

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewSettings"
}

### gui.impl.lobby.common.browser_view.BrowserViewSettings.isClosable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewSettings"
}

### gui.impl.lobby.common.browser_view.BrowserViewSettings.restoreBackground

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewSettings"
}

### gui.impl.lobby.common.browser_view.BrowserViewSettings.returnClb

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewSettings"
}

### gui.impl.lobby.common.browser_view.BrowserViewSettings.soundSpaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewSettings"
}

### gui.impl.lobby.common.browser_view.BrowserViewSettings.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewSettings"
}

### gui.impl.lobby.common.browser_view.BrowserViewSettings.useSpecialKeys

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewSettings"
}

### gui.impl.lobby.common.browser_view.BrowserViewSettings.viewFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewSettings"
}

### gui.impl.lobby.common.browser_view.BrowserViewSettings.waitingMessageID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewSettings"
}

### gui.impl.lobby.common.browser_view.BrowserViewSettings.webHandlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.browser_view.BrowserViewSettings"
}

### gui.impl.lobby.common.browser_view.IAppLoader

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

### gui.impl.lobby.common.browser_view.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.IAppLoader", 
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

### gui.impl.lobby.common.browser_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.impl.lobby.common.browser_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.browser_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.browser_view.makeSettings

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

### gui.impl.lobby.common.browser_view.webApiCollection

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

- gui.impl.lobby.common.browser_view.BrowserSettings — INHERITS → frameworks.wulf.view.view.ViewSettings (Runtime class __bases__)
- gui.impl.lobby.common.browser_view.BrowserViewModel — DECLARES_METHOD → gui.impl.lobby.common.browser_view.BrowserViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.BrowserViewModel — DECLARES_METHOD → gui.impl.lobby.common.browser_view.BrowserViewModel.getIsClosable (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.BrowserViewModel — DECLARES_METHOD → gui.impl.lobby.common.browser_view.BrowserViewModel.setIsClosable (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.BrowserViewModel — INHERITS → gui.impl.gen.view_models.common.browser_model.BrowserModel (Runtime class __bases__)
- gui.impl.lobby.common.browser_view.BrowserViewSettings — DECLARES_METHOD → gui.impl.lobby.common.browser_view.BrowserViewSettings._asdict (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.BrowserViewSettings — DECLARES_METHOD → gui.impl.lobby.common.browser_view.BrowserViewSettings._make (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.BrowserViewSettings — DECLARES_METHOD → gui.impl.lobby.common.browser_view.BrowserViewSettings._replace (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.BrowserViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.browser_view.BrowserViewSettings.allowRightClick (Runtime property descriptor)
- gui.impl.lobby.common.browser_view.BrowserViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.browser_view.BrowserViewSettings.disabledKeys (Runtime property descriptor)
- gui.impl.lobby.common.browser_view.BrowserViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.browser_view.BrowserViewSettings.isClosable (Runtime property descriptor)
- gui.impl.lobby.common.browser_view.BrowserViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.browser_view.BrowserViewSettings.restoreBackground (Runtime property descriptor)
- gui.impl.lobby.common.browser_view.BrowserViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.browser_view.BrowserViewSettings.returnClb (Runtime property descriptor)
- gui.impl.lobby.common.browser_view.BrowserViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.browser_view.BrowserViewSettings.soundSpaceID (Runtime property descriptor)
- gui.impl.lobby.common.browser_view.BrowserViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.browser_view.BrowserViewSettings.url (Runtime property descriptor)
- gui.impl.lobby.common.browser_view.BrowserViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.browser_view.BrowserViewSettings.useSpecialKeys (Runtime property descriptor)
- gui.impl.lobby.common.browser_view.BrowserViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.browser_view.BrowserViewSettings.viewFlags (Runtime property descriptor)
- gui.impl.lobby.common.browser_view.BrowserViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.browser_view.BrowserViewSettings.waitingMessageID (Runtime property descriptor)
- gui.impl.lobby.common.browser_view.BrowserViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.browser_view.BrowserViewSettings.webHandlers (Runtime property descriptor)
- gui.impl.lobby.common.browser_view.BrowserViewSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.common.browser_view.BrowserView — DECLARES_METHOD → gui.impl.lobby.common.browser_view.BrowserView._BrowserView__initSoundSpace (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.BrowserView — DECLARES_METHOD → gui.impl.lobby.common.browser_view.BrowserView._BrowserView__onBrowserObtained (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.BrowserView — DECLARES_METHOD → gui.impl.lobby.common.browser_view.BrowserView._BrowserView__onClose (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.BrowserView — DECLARES_METHOD → gui.impl.lobby.common.browser_view.BrowserView._BrowserView__setupBrowser (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.BrowserView — DECLARES_METHOD → gui.impl.lobby.common.browser_view.BrowserView._finalize (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.BrowserView — DECLARES_METHOD → gui.impl.lobby.common.browser_view.BrowserView._initialize (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.BrowserView — DECLARES_METHOD → gui.impl.lobby.common.browser_view.BrowserView._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.BrowserView — DECLARES_METHOD → gui.impl.lobby.common.browser_view.BrowserView.onCloseView (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.BrowserView — INHERITS → gui.impl.common.browser.Browser (Runtime class __bases__)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser._Browser__initBrowser (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser._Browser__loadBrowser (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser._Browser__onBrowserAddedHandler (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser._Browser__onCreateVebView (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser._Browser__onFocus (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser._Browser__onJsHostQuery (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser._Browser__onLoadEnd (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser._Browser__onLoadStart (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser._Browser__onLoadingStateChange (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser._Browser__onReload (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser._Browser__onTextureStateChanged (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser._Browser__onTitleChange (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser._Browser__onUnfocus (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser._finalize (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser._getEvents (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser.setBackUrl (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser.setWaitingMessage (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_METHOD → gui.impl.lobby.common.browser_view.Browser.showLoading (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_PROPERTY → gui.impl.lobby.common.browser_view.Browser.backUrl (Runtime property descriptor)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_PROPERTY → gui.impl.lobby.common.browser_view.Browser.browser (Runtime property descriptor)
- gui.impl.lobby.common.browser_view.Browser — DECLARES_PROPERTY → gui.impl.lobby.common.browser_view.Browser.url (Runtime property descriptor)
- gui.impl.lobby.common.browser_view.Browser — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.common.browser_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.browser_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.common.browser_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.common.browser_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.common.browser_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.common.browser_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.common.browser_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:19Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 76 relationships.
