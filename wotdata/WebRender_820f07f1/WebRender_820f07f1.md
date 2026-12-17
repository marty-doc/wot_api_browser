# WebRender runtime API

- Module: WebRender
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:53Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### WebRender

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "WebBrowserProvider"
  ]
}

### WebRender.WebBrowserProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "activate", 
    "allowZoom", 
    "cursor", 
    "focus", 
    "goBack", 
    "goForward", 
    "height", 
    "injectKeyEvent", 
    "injectKeyModifiers", 
    "injectMouseMoveEvent", 
    "injectMouseWheelEvent", 
    "invalidate", 
    "isLoading", 
    "loadURL", 
    "reload", 
    "resize", 
    "script", 
    "sendEvent", 
    "sendMessage", 
    "setZoomLevel", 
    "stop", 
    "unfocus", 
    "url", 
    "width"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### WebRender.WebBrowserProvider.activate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

activate(self: WebRender.WebBrowserProvider, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "activate(self: WebRender.WebBrowserProvider, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.allowZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

allowZoom(self: WebRender.WebBrowserProvider, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "allowZoom(self: WebRender.WebBrowserProvider, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.cursor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebRender.WebBrowserProvider"
}

### WebRender.WebBrowserProvider.focus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

focus(self: WebRender.WebBrowserProvider) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "focus(self: WebRender.WebBrowserProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.goBack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

goBack(self: WebRender.WebBrowserProvider) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "goBack(self: WebRender.WebBrowserProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.goForward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

goForward(self: WebRender.WebBrowserProvider) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "goForward(self: WebRender.WebBrowserProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.height

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebRender.WebBrowserProvider"
}

### WebRender.WebBrowserProvider.injectKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

injectKeyEvent(self: WebRender.WebBrowserProvider, arg0: KeyEvent) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "injectKeyEvent(self: WebRender.WebBrowserProvider, arg0: KeyEvent) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.injectKeyModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

injectKeyModifiers(self: WebRender.WebBrowserProvider, arg0: KeyEvent) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "injectKeyModifiers(self: WebRender.WebBrowserProvider, arg0: KeyEvent) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.injectMouseMoveEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

injectMouseMoveEvent(self: WebRender.WebBrowserProvider, arg0: int, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "injectMouseMoveEvent(self: WebRender.WebBrowserProvider, arg0: int, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.injectMouseWheelEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

injectMouseWheelEvent(self: WebRender.WebBrowserProvider, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "injectMouseWheelEvent(self: WebRender.WebBrowserProvider, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.invalidate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invalidate(self: WebRender.WebBrowserProvider) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invalidate(self: WebRender.WebBrowserProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.isLoading

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebRender.WebBrowserProvider"
}

### WebRender.WebBrowserProvider.loadURL

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

loadURL(self: WebRender.WebBrowserProvider, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "loadURL(self: WebRender.WebBrowserProvider, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.reload

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reload(self: WebRender.WebBrowserProvider) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reload(self: WebRender.WebBrowserProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.resize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resize(self: WebRender.WebBrowserProvider, arg0: int, arg1: int, arg2: float) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "resize(self: WebRender.WebBrowserProvider, arg0: int, arg1: int, arg2: float) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.script

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "WebRender.WebBrowserProvider"
}

### WebRender.WebBrowserProvider.sendEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

sendEvent(self: WebRender.WebBrowserProvider, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "sendEvent(self: WebRender.WebBrowserProvider, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.sendMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

sendMessage(self: WebRender.WebBrowserProvider, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "sendMessage(self: WebRender.WebBrowserProvider, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.setZoomLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZoomLevel(self: WebRender.WebBrowserProvider, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZoomLevel(self: WebRender.WebBrowserProvider, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: WebRender.WebBrowserProvider) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: WebRender.WebBrowserProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.unfocus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unfocus(self: WebRender.WebBrowserProvider) -> None


Attributes JSON:
{
  "owner_class": "WebRender.WebBrowserProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unfocus(self: WebRender.WebBrowserProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### WebRender.WebBrowserProvider.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebRender.WebBrowserProvider"
}

### WebRender.WebBrowserProvider.width

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WebRender.WebBrowserProvider"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.activate (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.allowZoom (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.focus (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.goBack (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.goForward (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.injectKeyEvent (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.injectKeyModifiers (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.injectMouseMoveEvent (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.injectMouseWheelEvent (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.invalidate (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.loadURL (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.reload (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.resize (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.sendEvent (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.sendMessage (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.setZoomLevel (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.stop (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_METHOD → WebRender.WebBrowserProvider.unfocus (Runtime class dictionary)
- WebRender.WebBrowserProvider — DECLARES_PROPERTY → WebRender.WebBrowserProvider.cursor (Runtime property descriptor)
- WebRender.WebBrowserProvider — DECLARES_PROPERTY → WebRender.WebBrowserProvider.height (Runtime property descriptor)
- WebRender.WebBrowserProvider — DECLARES_PROPERTY → WebRender.WebBrowserProvider.isLoading (Runtime property descriptor)
- WebRender.WebBrowserProvider — DECLARES_PROPERTY → WebRender.WebBrowserProvider.script (Runtime property descriptor)
- WebRender.WebBrowserProvider — DECLARES_PROPERTY → WebRender.WebBrowserProvider.url (Runtime property descriptor)
- WebRender.WebBrowserProvider — DECLARES_PROPERTY → WebRender.WebBrowserProvider.width (Runtime property descriptor)
- WebRender.WebBrowserProvider — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:53Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.
