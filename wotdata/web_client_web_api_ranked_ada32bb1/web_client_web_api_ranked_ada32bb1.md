# web.client_web_api.ranked runtime API

- Module: web.client_web_api.ranked
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:09Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### web.client_web_api.ranked

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BROWSER_BRIDGE_EVENT", 
    "BrowsersBridgeC2W", 
    "C2WHandler", 
    "RankedEventHandler", 
    "_ALLOWED_TOKENS", 
    "absolute_import", 
    "c2w", 
    "g_clientUpdateManager", 
    "g_eventBus"
  ]
}

### web.client_web_api.ranked.BROWSER_BRIDGE_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### web.client_web_api.ranked.BrowsersBridgeC2W

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BrowsersBridgeC2W__handleProxyData", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.ranked.BrowsersBridgeC2W._BrowsersBridgeC2W__handleProxyData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.ranked.BrowsersBridgeC2W"
}

### web.client_web_api.ranked.BrowsersBridgeC2W.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.ranked.BrowsersBridgeC2W"
}

### web.client_web_api.ranked.BrowsersBridgeC2W.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.ranked.BrowsersBridgeC2W"
}

### web.client_web_api.ranked.C2WHandler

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

### web.client_web_api.ranked.C2WHandler._C2WHandler__cachePrevious

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.ranked.C2WHandler"
}

### web.client_web_api.ranked.C2WHandler._C2WHandler__hashedEvent

- Kind: method
- Signature: (webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.ranked.C2WHandler"
}

### web.client_web_api.ranked.C2WHandler._C2WHandler__isDuplicate

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.ranked.C2WHandler"
}

### web.client_web_api.ranked.C2WHandler._sendWebEvent

- Kind: method
- Signature: (self, webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.ranked.C2WHandler"
}

### web.client_web_api.ranked.C2WHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.ranked.C2WHandler"
}

### web.client_web_api.ranked.C2WHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.ranked.C2WHandler"
}

### web.client_web_api.ranked.C2WHandler.preventIdentical

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.ranked.C2WHandler"
}

### web.client_web_api.ranked.RankedEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_RankedEventHandler__onTokensUpdate", 
    "_RankedEventHandler__sendTokens", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.ranked.RankedEventHandler._RankedEventHandler__onTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.ranked.RankedEventHandler"
}

### web.client_web_api.ranked.RankedEventHandler._RankedEventHandler__sendTokens

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.ranked.RankedEventHandler"
}

### web.client_web_api.ranked.RankedEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.ranked.RankedEventHandler"
}

### web.client_web_api.ranked.RankedEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.ranked.RankedEventHandler"
}

### web.client_web_api.ranked._ALLOWED_TOKENS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.set"
}

### web.client_web_api.ranked.c2w

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.client_web_api.ranked.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- web.client_web_api.ranked.BrowsersBridgeC2W — DECLARES_METHOD → web.client_web_api.ranked.BrowsersBridgeC2W._BrowsersBridgeC2W__handleProxyData (Runtime class dictionary)
- web.client_web_api.ranked.BrowsersBridgeC2W — DECLARES_METHOD → web.client_web_api.ranked.BrowsersBridgeC2W.fini (Runtime class dictionary)
- web.client_web_api.ranked.BrowsersBridgeC2W — DECLARES_METHOD → web.client_web_api.ranked.BrowsersBridgeC2W.init (Runtime class dictionary)
- web.client_web_api.ranked.BrowsersBridgeC2W — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.ranked.C2WHandler — DECLARES_METHOD → web.client_web_api.ranked.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.ranked.C2WHandler — DECLARES_METHOD → web.client_web_api.ranked.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.ranked.C2WHandler — DECLARES_METHOD → web.client_web_api.ranked.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.ranked.C2WHandler — DECLARES_METHOD → web.client_web_api.ranked.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.ranked.C2WHandler — DECLARES_METHOD → web.client_web_api.ranked.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.ranked.C2WHandler — DECLARES_METHOD → web.client_web_api.ranked.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.ranked.C2WHandler — DECLARES_PROPERTY → web.client_web_api.ranked.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.ranked.C2WHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.ranked.RankedEventHandler — DECLARES_METHOD → web.client_web_api.ranked.RankedEventHandler._RankedEventHandler__onTokensUpdate (Runtime class dictionary)
- web.client_web_api.ranked.RankedEventHandler — DECLARES_METHOD → web.client_web_api.ranked.RankedEventHandler._RankedEventHandler__sendTokens (Runtime class dictionary)
- web.client_web_api.ranked.RankedEventHandler — DECLARES_METHOD → web.client_web_api.ranked.RankedEventHandler.fini (Runtime class dictionary)
- web.client_web_api.ranked.RankedEventHandler — DECLARES_METHOD → web.client_web_api.ranked.RankedEventHandler.init (Runtime class dictionary)
- web.client_web_api.ranked.RankedEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.ranked — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:09Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 18 relationships.
