# gui.platform.base.response runtime API

- Module: gui.platform.base.response
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:36Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.platform.base.response

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Codes", 
    "PlatformResponse", 
    "Response", 
    "enum", 
    "httplib", 
    "typing"
  ]
}

### gui.platform.base.response.Codes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AUTHORIZATION_ERROR", 
    "HTTP_REQUEST_ERROR", 
    "POW_NOT_SOLVED", 
    "REQUEST_CANCELED", 
    "REQUEST_DESTROYED", 
    "REQUEST_TIMEOUT", 
    "SERVICE_DISABLED", 
    "SERVICE_NOT_STARTED", 
    "SUCCESS", 
    "UNEXPECTED_ERROR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.platform.base.response.PlatformResponse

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

### gui.platform.base.response.PlatformResponse._create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

### gui.platform.base.response.PlatformResponse._isError

- Kind: method
- Signature: (self, errorType, *errorNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

### gui.platform.base.response.PlatformResponse.createAuthorizationError

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

### gui.platform.base.response.PlatformResponse.createError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

### gui.platform.base.response.PlatformResponse.createHttpError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

### gui.platform.base.response.PlatformResponse.createPowNotSolved

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

### gui.platform.base.response.PlatformResponse.createRequestCanceled

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

### gui.platform.base.response.PlatformResponse.createRequestDestroyed

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

### gui.platform.base.response.PlatformResponse.createRequestTimeout

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

### gui.platform.base.response.PlatformResponse.createServiceDisabled

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

### gui.platform.base.response.PlatformResponse.createServiceNotStarted

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

### gui.platform.base.response.PlatformResponse.createSuccess

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

### gui.platform.base.response.PlatformResponse.createUnexpectedError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

### gui.platform.base.response.PlatformResponse.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

### gui.platform.base.response.PlatformResponse.isCreated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

### gui.platform.base.response.Response

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getCode", 
    "getData", 
    "getExtraCode", 
    "getHeaders", 
    "getTxtString", 
    "isSuccess"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract._Response"
  ]
}

### gui.platform.base.response.Response.getCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.Response"
}

### gui.platform.base.response.Response.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.Response"
}

### gui.platform.base.response.Response.getExtraCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.Response"
}

### gui.platform.base.response.Response.getHeaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.Response"
}

### gui.platform.base.response.Response.getTxtString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.Response"
}

### gui.platform.base.response.Response.isSuccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.response.Response"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.base.response.Codes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.platform.base.response.PlatformResponse — DECLARES_METHOD → gui.platform.base.response.PlatformResponse._create (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse — DECLARES_METHOD → gui.platform.base.response.PlatformResponse._isError (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse — DECLARES_METHOD → gui.platform.base.response.PlatformResponse.createAuthorizationError (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse — DECLARES_METHOD → gui.platform.base.response.PlatformResponse.createError (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse — DECLARES_METHOD → gui.platform.base.response.PlatformResponse.createHttpError (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse — DECLARES_METHOD → gui.platform.base.response.PlatformResponse.createPowNotSolved (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse — DECLARES_METHOD → gui.platform.base.response.PlatformResponse.createRequestCanceled (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse — DECLARES_METHOD → gui.platform.base.response.PlatformResponse.createRequestDestroyed (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse — DECLARES_METHOD → gui.platform.base.response.PlatformResponse.createRequestTimeout (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse — DECLARES_METHOD → gui.platform.base.response.PlatformResponse.createServiceDisabled (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse — DECLARES_METHOD → gui.platform.base.response.PlatformResponse.createServiceNotStarted (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse — DECLARES_METHOD → gui.platform.base.response.PlatformResponse.createSuccess (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse — DECLARES_METHOD → gui.platform.base.response.PlatformResponse.createUnexpectedError (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse — DECLARES_METHOD → gui.platform.base.response.PlatformResponse.getData (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse — DECLARES_PROPERTY → gui.platform.base.response.PlatformResponse.isCreated (Runtime property descriptor)
- gui.platform.base.response.PlatformResponse — INHERITS → gui.shared.utils.requesters.abstract.Response (Runtime class __bases__)
- gui.platform.base.response.Response — DECLARES_METHOD → gui.platform.base.response.Response.getCode (Runtime class dictionary)
- gui.platform.base.response.Response — DECLARES_METHOD → gui.platform.base.response.Response.getData (Runtime class dictionary)
- gui.platform.base.response.Response — DECLARES_METHOD → gui.platform.base.response.Response.getExtraCode (Runtime class dictionary)
- gui.platform.base.response.Response — DECLARES_METHOD → gui.platform.base.response.Response.getHeaders (Runtime class dictionary)
- gui.platform.base.response.Response — DECLARES_METHOD → gui.platform.base.response.Response.getTxtString (Runtime class dictionary)
- gui.platform.base.response.Response — DECLARES_METHOD → gui.platform.base.response.Response.isSuccess (Runtime class dictionary)
- gui.platform.base.response.Response — INHERITS → gui.shared.utils.requesters.abstract._Response (Runtime class __bases__)
- gui.platform.base.response — IMPORTS → enum (Runtime module namespace reference)
- gui.platform.base.response — IMPORTS → httplib (Runtime module namespace reference)
- gui.platform.base.response — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:36Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 27 relationships.
