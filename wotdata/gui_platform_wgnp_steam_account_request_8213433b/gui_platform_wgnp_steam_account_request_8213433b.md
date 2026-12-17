# gui.platform.wgnp.steam_account.request runtime API

- Module: gui.platform.wgnp.steam_account.request
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:39Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.platform.wgnp.steam_account.request

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AddEmailParams", 
    "ConfirmEmailParams", 
    "EmailStatusParams", 
    "Params", 
    "WGNPSteamAccEmailAddResponse", 
    "WGNPSteamAccEmailConfirmResponse", 
    "WG_GAMES"
  ]
}

### gui.platform.wgnp.steam_account.request.AddEmailParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "headers", 
    "method", 
    "postData", 
    "proofOfWorkURL", 
    "queryParams", 
    "response", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

### gui.platform.wgnp.steam_account.request.ConfirmEmailParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "headers", 
    "method", 
    "response", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

### gui.platform.wgnp.steam_account.request.EmailStatusParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "headers", 
    "method", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

### gui.platform.wgnp.steam_account.request.Params

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.platform.wgnp.steam_account.request.Params._addHost

- Kind: method
- Signature: (self, host, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.request.Params", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "host", 
      "url"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/request.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.steam_account.request.Params._prepareHeaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.request.Params", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/request.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.steam_account.request.Params._prepareUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.request.Params", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/request.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.steam_account.request.Params.encodePostData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.request.Params", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/request.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.steam_account.request.Params.getHash

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.request.Params", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/request.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailBannedInCountry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse"
}

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse"
}

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailInvalid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse"
}

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailMaxLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse"
}

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailMinLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse"
}

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailRestrictedByCountry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse"
}

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isRequestLimitExceeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse"
}

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.requestRestrictedUntilTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse"
}

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isConfirmationCodeDeactivated", 
    "isConfirmationCodeExpired", 
    "isConfirmationCodeIncorrect"
  ], 
  "bases": [
    "gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse"
  ]
}

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeDeactivated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse"
}

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeExpired

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse"
}

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeIncorrect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse"
}

### gui.platform.wgnp.steam_account.request.WG_GAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.wgnp.steam_account.request.AddEmailParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.steam_account.request.ConfirmEmailParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.steam_account.request.EmailStatusParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.steam_account.request.Params — DECLARES_METHOD → gui.platform.wgnp.steam_account.request.Params._addHost (Runtime class dictionary)
- gui.platform.wgnp.steam_account.request.Params — DECLARES_METHOD → gui.platform.wgnp.steam_account.request.Params._prepareHeaders (Runtime class dictionary)
- gui.platform.wgnp.steam_account.request.Params — DECLARES_METHOD → gui.platform.wgnp.steam_account.request.Params._prepareUrl (Runtime class dictionary)
- gui.platform.wgnp.steam_account.request.Params — DECLARES_METHOD → gui.platform.wgnp.steam_account.request.Params.encodePostData (Runtime class dictionary)
- gui.platform.wgnp.steam_account.request.Params — DECLARES_METHOD → gui.platform.wgnp.steam_account.request.Params.getHash (Runtime class dictionary)
- gui.platform.wgnp.steam_account.request.Params — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailBannedInCountry (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailForbidden (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailInvalid (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailMaxLength (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailMinLength (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailRestrictedByCountry (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isRequestLimitExceeded (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.requestRestrictedUntilTime (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse — INHERITS → gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse (Runtime class __bases__)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeDeactivated (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeExpired (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeIncorrect (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse — INHERITS → gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:39Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 22 relationships.
