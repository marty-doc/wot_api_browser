# gui.platform.base.request runtime API

- Module: gui.platform.base.request
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:35Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### gui.platform.base.request

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ACCEPTED_HTTP_CODES", 
    "AsyncReturn", 
    "BigWorld", 
    "CURRENT_REALM", 
    "ContentType", 
    "Enum", 
    "IWebController", 
    "POLLING_PERIOD", 
    "POLLING_REQUEST_TIMEOUT", 
    "Params", 
    "PlatformResponse", 
    "REQUEST_TIMEOUT", 
    "Request", 
    "SOLVE_POW_TIMEOUT", 
    "WG_GAMES", 
    "_solvePow", 
    "_urlFetcher", 
    "adisp", 
    "copy", 
    "dependency", 
    "getClientVersion", 
    "hashlib", 
    "httplib", 
    "json", 
    "logger", 
    "noexceptReturn", 
    "partial", 
    "soft_exception", 
    "typing", 
    "urllib", 
    "urlparse", 
    "wg_async"
  ]
}

### gui.platform.base.request.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.platform.base.request.CURRENT_REALM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.platform.base.request.ContentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "FORM_DATA", 
    "FORM_URLENCODED", 
    "JSON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.platform.base.request.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.platform.base.request.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.Enum"
}

### gui.platform.base.request.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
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

### gui.platform.base.request.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.IWebController"
}

### gui.platform.base.request.POLLING_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.platform.base.request.POLLING_REQUEST_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.platform.base.request.Params

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_addHost", 
    "_prepareHeaders", 
    "_prepareUrl", 
    "addUserAgentHeader", 
    "auth", 
    "encodePostData", 
    "getHash", 
    "headers", 
    "method", 
    "postData", 
    "proofOfWorkURL", 
    "queryParams", 
    "response", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.base.request.Params._addHost

- Kind: method
- Signature: (self, host, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.Params"
}

### gui.platform.base.request.Params._prepareHeaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.Params"
}

### gui.platform.base.request.Params._prepareUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.Params"
}

### gui.platform.base.request.Params.encodePostData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.Params"
}

### gui.platform.base.request.Params.getHash

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.Params"
}

### gui.platform.base.request.PlatformResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_create", 
    "_isError", 
    "createAuthorizationError", 
    "createError", 
    "createHttpError", 
    "createPowNotSolved", 
    "createRequestCanceled", 
    "createRequestDestroyed", 
    "createRequestTimeout", 
    "createServiceDisabled", 
    "createServiceNotStarted", 
    "createSuccess", 
    "createUnexpectedError", 
    "getData", 
    "isCreated"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.Response"
  ]
}

### gui.platform.base.request.PlatformResponse._create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

### gui.platform.base.request.PlatformResponse._isError

- Kind: method
- Signature: (self, errorType, *errorNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

### gui.platform.base.request.PlatformResponse.createAuthorizationError

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

### gui.platform.base.request.PlatformResponse.createError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

### gui.platform.base.request.PlatformResponse.createHttpError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

### gui.platform.base.request.PlatformResponse.createPowNotSolved

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

### gui.platform.base.request.PlatformResponse.createRequestCanceled

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

### gui.platform.base.request.PlatformResponse.createRequestDestroyed

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

### gui.platform.base.request.PlatformResponse.createRequestTimeout

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

### gui.platform.base.request.PlatformResponse.createServiceDisabled

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

### gui.platform.base.request.PlatformResponse.createServiceNotStarted

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

### gui.platform.base.request.PlatformResponse.createSuccess

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

### gui.platform.base.request.PlatformResponse.createUnexpectedError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

### gui.platform.base.request.PlatformResponse.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

### gui.platform.base.request.PlatformResponse.isCreated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

### gui.platform.base.request.REQUEST_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.platform.base.request.Request

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_Request__loadResponse", 
    "_fetchUrl", 
    "_getAccessTokenData", 
    "_logger", 
    "_pollResponseCallback", 
    "_solvePoW", 
    "cancel", 
    "isCanceled", 
    "params", 
    "requestId", 
    "send", 
    "webCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.base.request.Request._Request__loadResponse

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.Request"
}

### gui.platform.base.request.Request._fetchUrl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.Request"
}

### gui.platform.base.request.Request._getAccessTokenData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.Request"
}

### gui.platform.base.request.Request._pollResponseCallback

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.Request"
}

### gui.platform.base.request.Request._solvePoW

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.Request"
}

### gui.platform.base.request.Request.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.Request"
}

### gui.platform.base.request.Request.send

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.request.Request"
}

### gui.platform.base.request.SOLVE_POW_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.platform.base.request.WG_GAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "BLITZ", 
    "GENERALS", 
    "MOB", 
    "TANKS", 
    "WARPLANES", 
    "WARSHIPS", 
    "WEB"
  ], 
  "bases": []
}

### gui.platform.base.request._solvePow

- Kind: function
- Signature: (version, complexity, timestamp, resource, extension, randomString, timeout, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.platform.base.request._urlFetcher

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.platform.base.request.getClientVersion

- Kind: function
- Signature: (force=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.platform.base.request.noexceptReturn

- Kind: function
- Signature: (returnOnExcept)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.platform.base.request.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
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

- gui.platform.base.request.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.platform.base.request.ContentType — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.platform.base.request.ContentType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.platform.base.request.Enum — DECLARES_METHOD → gui.platform.base.request.Enum._convert (Runtime class dictionary)
- gui.platform.base.request.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.addListener (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.changeState (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.fini (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.getAccountProfile (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.getClanCommonData (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.getClanDbID (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.getClanDossier (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.getLimits (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.getStateID (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.getWebRequester (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.init (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.invalidate (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.isAvailable (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.isEnabled (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.isLoggedOn (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.login (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.onStateUpdated (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.removeListener (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.requestUsers (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.resyncLogin (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.sendRequest (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.start (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.stop (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_METHOD → gui.platform.base.request.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.platform.base.request.IWebController — DECLARES_PROPERTY → gui.platform.base.request.IWebController.isStarted (Runtime property descriptor)
- gui.platform.base.request.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.request.Params — DECLARES_METHOD → gui.platform.base.request.Params._addHost (Runtime class dictionary)
- gui.platform.base.request.Params — DECLARES_METHOD → gui.platform.base.request.Params._prepareHeaders (Runtime class dictionary)
- gui.platform.base.request.Params — DECLARES_METHOD → gui.platform.base.request.Params._prepareUrl (Runtime class dictionary)
- gui.platform.base.request.Params — DECLARES_METHOD → gui.platform.base.request.Params.encodePostData (Runtime class dictionary)
- gui.platform.base.request.Params — DECLARES_METHOD → gui.platform.base.request.Params.getHash (Runtime class dictionary)
- gui.platform.base.request.Params — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.request.PlatformResponse — DECLARES_METHOD → gui.platform.base.request.PlatformResponse._create (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse — DECLARES_METHOD → gui.platform.base.request.PlatformResponse._isError (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse — DECLARES_METHOD → gui.platform.base.request.PlatformResponse.createAuthorizationError (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse — DECLARES_METHOD → gui.platform.base.request.PlatformResponse.createError (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse — DECLARES_METHOD → gui.platform.base.request.PlatformResponse.createHttpError (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse — DECLARES_METHOD → gui.platform.base.request.PlatformResponse.createPowNotSolved (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse — DECLARES_METHOD → gui.platform.base.request.PlatformResponse.createRequestCanceled (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse — DECLARES_METHOD → gui.platform.base.request.PlatformResponse.createRequestDestroyed (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse — DECLARES_METHOD → gui.platform.base.request.PlatformResponse.createRequestTimeout (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse — DECLARES_METHOD → gui.platform.base.request.PlatformResponse.createServiceDisabled (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse — DECLARES_METHOD → gui.platform.base.request.PlatformResponse.createServiceNotStarted (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse — DECLARES_METHOD → gui.platform.base.request.PlatformResponse.createSuccess (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse — DECLARES_METHOD → gui.platform.base.request.PlatformResponse.createUnexpectedError (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse — DECLARES_METHOD → gui.platform.base.request.PlatformResponse.getData (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse — DECLARES_PROPERTY → gui.platform.base.request.PlatformResponse.isCreated (Runtime property descriptor)
- gui.platform.base.request.PlatformResponse — INHERITS → gui.shared.utils.requesters.abstract.Response (Runtime class __bases__)
- gui.platform.base.request.Request — DECLARES_METHOD → gui.platform.base.request.Request._Request__loadResponse (Runtime class dictionary)
- gui.platform.base.request.Request — DECLARES_METHOD → gui.platform.base.request.Request._fetchUrl (Runtime class dictionary)
- gui.platform.base.request.Request — DECLARES_METHOD → gui.platform.base.request.Request._getAccessTokenData (Runtime class dictionary)
- gui.platform.base.request.Request — DECLARES_METHOD → gui.platform.base.request.Request._pollResponseCallback (Runtime class dictionary)
- gui.platform.base.request.Request — DECLARES_METHOD → gui.platform.base.request.Request._solvePoW (Runtime class dictionary)
- gui.platform.base.request.Request — DECLARES_METHOD → gui.platform.base.request.Request.cancel (Runtime class dictionary)
- gui.platform.base.request.Request — DECLARES_METHOD → gui.platform.base.request.Request.send (Runtime class dictionary)
- gui.platform.base.request.Request — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.request.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.request — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.platform.base.request — IMPORTS → adisp (Runtime module namespace reference)
- gui.platform.base.request — IMPORTS → copy (Runtime module namespace reference)
- gui.platform.base.request — IMPORTS → gui.platform.base.logger (Runtime module namespace reference)
- gui.platform.base.request — IMPORTS → hashlib (Runtime module namespace reference)
- gui.platform.base.request — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.platform.base.request — IMPORTS → httplib (Runtime module namespace reference)
- gui.platform.base.request — IMPORTS → json (Runtime module namespace reference)
- gui.platform.base.request — IMPORTS → soft_exception (Runtime module namespace reference)
- gui.platform.base.request — IMPORTS → typing (Runtime module namespace reference)
- gui.platform.base.request — IMPORTS → urllib (Runtime module namespace reference)
- gui.platform.base.request — IMPORTS → urlparse (Runtime module namespace reference)
- gui.platform.base.request — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:35Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 77 relationships.
