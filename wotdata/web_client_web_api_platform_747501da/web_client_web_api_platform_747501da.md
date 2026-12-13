# web.client_web_api.platform runtime API

- Module: web.client_web_api.platform
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:09Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### web.client_web_api.platform

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "C2WHandler", 
    "IPublishPlatform", 
    "PlatformEventHandler", 
    "absolute_import", 
    "c2w", 
    "dependency", 
    "typing"
  ]
}

### web.client_web_api.platform.C2WHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.client_web_api.platform.C2WHandler._C2WHandler__cachePrevious

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.platform.C2WHandler"
}

### web.client_web_api.platform.C2WHandler._C2WHandler__hashedEvent

- Kind: method
- Signature: (webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.platform.C2WHandler"
}

### web.client_web_api.platform.C2WHandler._C2WHandler__isDuplicate

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.platform.C2WHandler"
}

### web.client_web_api.platform.C2WHandler._sendWebEvent

- Kind: method
- Signature: (self, webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.platform.C2WHandler"
}

### web.client_web_api.platform.C2WHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.platform.C2WHandler"
}

### web.client_web_api.platform.C2WHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.platform.C2WHandler"
}

### web.client_web_api.platform.C2WHandler.preventIdentical

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.platform.C2WHandler"
}

### web.client_web_api.platform.IPublishPlatform

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "fini", 
    "init", 
    "isConnected", 
    "isInited", 
    "onOverlay", 
    "onPayment"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.client_web_api.platform.IPublishPlatform.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.platform.IPublishPlatform"
}

### web.client_web_api.platform.IPublishPlatform.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.platform.IPublishPlatform"
}

### web.client_web_api.platform.IPublishPlatform.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.platform.IPublishPlatform"
}

### web.client_web_api.platform.IPublishPlatform.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.platform.IPublishPlatform"
}

### web.client_web_api.platform.PlatformEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PlatformEventHandler__onOverlay", 
    "_PlatformEventHandler__onPayment", 
    "_PlatformEventHandler__platform", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.platform.PlatformEventHandler._PlatformEventHandler__onOverlay

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.platform.PlatformEventHandler"
}

### web.client_web_api.platform.PlatformEventHandler._PlatformEventHandler__onPayment

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.platform.PlatformEventHandler"
}

### web.client_web_api.platform.PlatformEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.platform.PlatformEventHandler"
}

### web.client_web_api.platform.PlatformEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.platform.PlatformEventHandler"
}

### web.client_web_api.platform.c2w

- Kind: function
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

- web.client_web_api.platform.C2WHandler — DECLARES_METHOD → web.client_web_api.platform.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.platform.C2WHandler — DECLARES_METHOD → web.client_web_api.platform.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.platform.C2WHandler — DECLARES_METHOD → web.client_web_api.platform.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.platform.C2WHandler — DECLARES_METHOD → web.client_web_api.platform.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.platform.C2WHandler — DECLARES_METHOD → web.client_web_api.platform.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.platform.C2WHandler — DECLARES_METHOD → web.client_web_api.platform.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.platform.C2WHandler — DECLARES_PROPERTY → web.client_web_api.platform.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.platform.C2WHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.platform.IPublishPlatform — DECLARES_METHOD → web.client_web_api.platform.IPublishPlatform.fini (Runtime class dictionary)
- web.client_web_api.platform.IPublishPlatform — DECLARES_METHOD → web.client_web_api.platform.IPublishPlatform.init (Runtime class dictionary)
- web.client_web_api.platform.IPublishPlatform — DECLARES_METHOD → web.client_web_api.platform.IPublishPlatform.isConnected (Runtime class dictionary)
- web.client_web_api.platform.IPublishPlatform — DECLARES_METHOD → web.client_web_api.platform.IPublishPlatform.isInited (Runtime class dictionary)
- web.client_web_api.platform.IPublishPlatform — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.platform.PlatformEventHandler — DECLARES_METHOD → web.client_web_api.platform.PlatformEventHandler._PlatformEventHandler__onOverlay (Runtime class dictionary)
- web.client_web_api.platform.PlatformEventHandler — DECLARES_METHOD → web.client_web_api.platform.PlatformEventHandler._PlatformEventHandler__onPayment (Runtime class dictionary)
- web.client_web_api.platform.PlatformEventHandler — DECLARES_METHOD → web.client_web_api.platform.PlatformEventHandler.fini (Runtime class dictionary)
- web.client_web_api.platform.PlatformEventHandler — DECLARES_METHOD → web.client_web_api.platform.PlatformEventHandler.init (Runtime class dictionary)
- web.client_web_api.platform.PlatformEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.platform — IMPORTS → helpers.dependency (Runtime module namespace reference)
- web.client_web_api.platform — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:09Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 20 relationships.
