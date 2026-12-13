# gui.platform.wgnp.steam_account.response runtime API

- Module: gui.platform.wgnp.steam_account.response
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:41Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.platform.wgnp.steam_account.response

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "PlatformResponse", 
    "WGNPSteamAccEmailAddResponse", 
    "WGNPSteamAccEmailConfirmResponse", 
    "WGNPSteamEmailActionResponse"
  ]
}

### gui.platform.wgnp.steam_account.response.PlatformResponse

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

### gui.platform.wgnp.steam_account.response.PlatformResponse._create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.response.PlatformResponse"
}

### gui.platform.wgnp.steam_account.response.PlatformResponse._isError

- Kind: method
- Signature: (self, errorType, *errorNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.response.PlatformResponse"
}

### gui.platform.wgnp.steam_account.response.PlatformResponse.createAuthorizationError

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.response.PlatformResponse"
}

### gui.platform.wgnp.steam_account.response.PlatformResponse.createError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.response.PlatformResponse"
}

### gui.platform.wgnp.steam_account.response.PlatformResponse.createHttpError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.response.PlatformResponse"
}

### gui.platform.wgnp.steam_account.response.PlatformResponse.createPowNotSolved

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.response.PlatformResponse"
}

### gui.platform.wgnp.steam_account.response.PlatformResponse.createRequestCanceled

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.response.PlatformResponse"
}

### gui.platform.wgnp.steam_account.response.PlatformResponse.createRequestDestroyed

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.response.PlatformResponse"
}

### gui.platform.wgnp.steam_account.response.PlatformResponse.createRequestTimeout

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.response.PlatformResponse"
}

### gui.platform.wgnp.steam_account.response.PlatformResponse.createServiceDisabled

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.response.PlatformResponse"
}

### gui.platform.wgnp.steam_account.response.PlatformResponse.createServiceNotStarted

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.response.PlatformResponse"
}

### gui.platform.wgnp.steam_account.response.PlatformResponse.createSuccess

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.response.PlatformResponse"
}

### gui.platform.wgnp.steam_account.response.PlatformResponse.createUnexpectedError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.response.PlatformResponse"
}

### gui.platform.wgnp.steam_account.response.PlatformResponse.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.response.PlatformResponse"
}

### gui.platform.wgnp.steam_account.response.PlatformResponse.isCreated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.response.PlatformResponse"
}

### gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "isEmailBannedInCountry", 
    "isEmailForbidden", 
    "isEmailInvalid", 
    "isEmailMaxLength", 
    "isEmailMinLength", 
    "isEmailRestrictedByCountry", 
    "isRequestLimitExceeded", 
    "requestRestrictedUntilTime"
  ], 
  "bases": [
    "gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse"
  ]
}

### gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse.isEmailBannedInCountry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse"
}

### gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse.isEmailForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse"
}

### gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse.isEmailInvalid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse"
}

### gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse.isEmailMaxLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse"
}

### gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse.isEmailMinLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse"
}

### gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse.isEmailRestrictedByCountry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse"
}

### gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse.isRequestLimitExceeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse"
}

### gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse.requestRestrictedUntilTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse"
}

### gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailConfirmResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isConfirmationCodeDeactivated", 
    "isConfirmationCodeExpired", 
    "isConfirmationCodeIncorrect"
  ], 
  "bases": [
    "gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse"
  ]
}

### gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeDeactivated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailConfirmResponse"
}

### gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeExpired

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailConfirmResponse"
}

### gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeIncorrect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailConfirmResponse"
}

### gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isAccountAlreadyHasEmail", 
    "isEmailAlreadyTaken"
  ], 
  "bases": [
    "gui.platform.base.response.PlatformResponse"
  ]
}

### gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse.isAccountAlreadyHasEmail

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse"
}

### gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse.isEmailAlreadyTaken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.wgnp.steam_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.steam_account.response.PlatformResponse._create (Runtime class dictionary)
- gui.platform.wgnp.steam_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.steam_account.response.PlatformResponse._isError (Runtime class dictionary)
- gui.platform.wgnp.steam_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.steam_account.response.PlatformResponse.createAuthorizationError (Runtime class dictionary)
- gui.platform.wgnp.steam_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.steam_account.response.PlatformResponse.createError (Runtime class dictionary)
- gui.platform.wgnp.steam_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.steam_account.response.PlatformResponse.createHttpError (Runtime class dictionary)
- gui.platform.wgnp.steam_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.steam_account.response.PlatformResponse.createPowNotSolved (Runtime class dictionary)
- gui.platform.wgnp.steam_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.steam_account.response.PlatformResponse.createRequestCanceled (Runtime class dictionary)
- gui.platform.wgnp.steam_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.steam_account.response.PlatformResponse.createRequestDestroyed (Runtime class dictionary)
- gui.platform.wgnp.steam_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.steam_account.response.PlatformResponse.createRequestTimeout (Runtime class dictionary)
- gui.platform.wgnp.steam_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.steam_account.response.PlatformResponse.createServiceDisabled (Runtime class dictionary)
- gui.platform.wgnp.steam_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.steam_account.response.PlatformResponse.createServiceNotStarted (Runtime class dictionary)
- gui.platform.wgnp.steam_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.steam_account.response.PlatformResponse.createSuccess (Runtime class dictionary)
- gui.platform.wgnp.steam_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.steam_account.response.PlatformResponse.createUnexpectedError (Runtime class dictionary)
- gui.platform.wgnp.steam_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.steam_account.response.PlatformResponse.getData (Runtime class dictionary)
- gui.platform.wgnp.steam_account.response.PlatformResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.response.PlatformResponse.isCreated (Runtime property descriptor)
- gui.platform.wgnp.steam_account.response.PlatformResponse — INHERITS → gui.shared.utils.requesters.abstract.Response (Runtime class __bases__)
- gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse.isEmailBannedInCountry (Runtime property descriptor)
- gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse.isEmailForbidden (Runtime property descriptor)
- gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse.isEmailInvalid (Runtime property descriptor)
- gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse.isEmailMaxLength (Runtime property descriptor)
- gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse.isEmailMinLength (Runtime property descriptor)
- gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse.isEmailRestrictedByCountry (Runtime property descriptor)
- gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse.isRequestLimitExceeded (Runtime property descriptor)
- gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse.requestRestrictedUntilTime (Runtime property descriptor)
- gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailAddResponse — INHERITS → gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse (Runtime class __bases__)
- gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeDeactivated (Runtime property descriptor)
- gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeExpired (Runtime property descriptor)
- gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeIncorrect (Runtime property descriptor)
- gui.platform.wgnp.steam_account.response.WGNPSteamAccEmailConfirmResponse — INHERITS → gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse (Runtime class __bases__)
- gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse.isAccountAlreadyHasEmail (Runtime property descriptor)
- gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse.isEmailAlreadyTaken (Runtime property descriptor)
- gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse — INHERITS → gui.platform.base.response.PlatformResponse (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:41Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 32 relationships.
