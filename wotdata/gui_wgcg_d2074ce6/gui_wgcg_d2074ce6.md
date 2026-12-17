# gui.wgcg runtime API

- Module: gui.wgcg
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:45Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.wgcg

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "IWebController", 
    "IWotShopController", 
    "agate", 
    "base", 
    "clan", 
    "clan_supply", 
    "craftmachine", 
    "elen", 
    "external_battle_handlers", 
    "factory", 
    "friends_service", 
    "getWebServicesConfig", 
    "gift_system", 
    "hof", 
    "ingame_tournaments", 
    "loadouts_assistant", 
    "mapbox", 
    "promo_screens", 
    "rank", 
    "requests", 
    "settings", 
    "states", 
    "strongholds", 
    "subscriptions", 
    "uilogging", 
    "utils", 
    "w2gt", 
    "web_controller", 
    "wot_shop"
  ]
}

### gui.wgcg.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.IWebController"
}

### gui.wgcg.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.IWotShopController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.wgcg.wot_shop.controller.IShopController"
  ]
}

### gui.wgcg.getWebServicesConfig

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "manager"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/__init__.py", 
    "first_line": 9, 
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

- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.addListener (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.changeState (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.fini (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.getAccountProfile (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.getClanCommonData (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.getClanDbID (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.getClanDossier (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.getLimits (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.getStateID (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.getWebRequester (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.init (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.invalidate (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.isAvailable (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.isEnabled (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.isLoggedOn (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.login (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.onStateUpdated (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.removeListener (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.requestUsers (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.resyncLogin (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.sendRequest (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.start (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.stop (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_METHOD → gui.wgcg.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.wgcg.IWebController — DECLARES_PROPERTY → gui.wgcg.IWebController.isStarted (Runtime property descriptor)
- gui.wgcg.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.IWotShopController — INHERITS → gui.wgcg.wot_shop.controller.IShopController (Runtime class __bases__)
- gui.wgcg — IMPORTS → gui.wgcg.agate (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.base (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.clan (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.clan_supply (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.craftmachine (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.elen (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.external_battle_handlers (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.factory (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.friends_service (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.gift_system (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.hof (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.ingame_tournaments (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.loadouts_assistant (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.mapbox (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.promo_screens (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.rank (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.requests (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.settings (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.states (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.strongholds (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.subscriptions (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.uilogging (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.utils (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.w2gt (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.web_controller (Runtime module namespace reference)
- gui.wgcg — IMPORTS → gui.wgcg.wot_shop (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:45Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 55 relationships.
