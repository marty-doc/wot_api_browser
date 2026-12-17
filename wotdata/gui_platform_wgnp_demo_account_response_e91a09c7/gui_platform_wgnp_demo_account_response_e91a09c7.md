# gui.platform.wgnp.demo_account.response runtime API

- Module: gui.platform.wgnp.demo_account.response
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:35Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### gui.platform.wgnp.demo_account.response

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "PlatformResponse", 
    "REQUEST_TIMEOUT", 
    "WGNPDemoAccChangeNicknameResponse", 
    "WGNPDemoAccCredentialsActionResponse", 
    "WGNPDemoAccCredentialsAddResponse", 
    "WGNPDemoAccCredentialsConfirmResponse", 
    "WGNPDemoAccValidateNicknameResponse"
  ]
}

### gui.platform.wgnp.demo_account.response.PlatformResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### gui.platform.wgnp.demo_account.response.PlatformResponse._create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.response.PlatformResponse", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "code", 
      "extraCode", 
      "txtStr", 
      "data", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/platform/base/response.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.response.PlatformResponse._isError

- Kind: method
- Signature: (self, errorType, *errorNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.response.PlatformResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/response.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.response.PlatformResponse.createAuthorizationError

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.response.PlatformResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/response.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.response.PlatformResponse.createError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.response.PlatformResponse", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "code", 
      "extraCode", 
      "txtStr", 
      "data", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [
      "503", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/platform/base/response.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.response.PlatformResponse.createHttpError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.response.PlatformResponse", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "extraCode", 
      "txtStr", 
      "data", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/platform/base/response.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.response.PlatformResponse.createPowNotSolved

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.response.PlatformResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/response.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.response.PlatformResponse.createRequestCanceled

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.response.PlatformResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/response.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.response.PlatformResponse.createRequestDestroyed

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.response.PlatformResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/response.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.response.PlatformResponse.createRequestTimeout

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.response.PlatformResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/response.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.response.PlatformResponse.createServiceDisabled

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.response.PlatformResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/response.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.response.PlatformResponse.createServiceNotStarted

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.response.PlatformResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/response.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.response.PlatformResponse.createSuccess

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.response.PlatformResponse", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "extraCode", 
      "txtStr", 
      "data", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [
      "200", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/platform/base/response.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.response.PlatformResponse.createUnexpectedError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.response.PlatformResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "txtStr"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/platform/base/response.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.response.PlatformResponse.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.response.PlatformResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/response.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.response.PlatformResponse.isCreated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.PlatformResponse"
}

### gui.platform.wgnp.demo_account.response.REQUEST_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "isAuthTokenDenied", 
    "isAuthTokenExpired", 
    "isCostEmpty", 
    "isCostInvalid", 
    "isCurrencyBanned", 
    "isFreeCostUnavailable", 
    "isGameEmpty", 
    "isGameInvalid", 
    "isNEGold", 
    "isNameEmpty", 
    "isNameExists", 
    "isNameForbidden", 
    "isNameInvalid", 
    "isNameMaxLength", 
    "isNameMinLength", 
    "isNeedNicknameStatusCheck", 
    "isRequestTimeout", 
    "isTimeout", 
    "isViaMaxLength"
  ], 
  "bases": [
    "gui.platform.base.response.PlatformResponse"
  ]
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isAuthTokenDenied

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isAuthTokenExpired

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isCostEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isCostInvalid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isCurrencyBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isFreeCostUnavailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isGameEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isGameInvalid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isNEGold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isNameEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isNameExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isNameForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isNameInvalid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isNameMaxLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isNameMinLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isNeedNicknameStatusCheck

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isRequestTimeout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isTimeout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isViaMaxLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isAccountAlreadyHasLogin", 
    "isLoginAlreadyTaken"
  ], 
  "bases": [
    "gui.platform.base.response.PlatformResponse"
  ]
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse.isAccountAlreadyHasLogin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse.isLoginAlreadyTaken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "isCredentialsNotFound", 
    "isLoginEmpty", 
    "isLoginInvalid", 
    "isLoginMaxLength", 
    "isLoginMinLength", 
    "isPasswordEmpty", 
    "isPasswordInvalid", 
    "isPasswordMaxLength", 
    "isPasswordMinLength", 
    "isPasswordWeak", 
    "isRequestLimitExceeded", 
    "isRestrictedByCountryPolicy", 
    "requestRestrictedUntilTime"
  ], 
  "bases": [
    "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse"
  ]
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isCredentialsNotFound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isLoginEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isLoginInvalid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isLoginMaxLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isLoginMinLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isPasswordEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isPasswordInvalid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isPasswordMaxLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isPasswordMinLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isPasswordWeak

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isRequestLimitExceeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isRestrictedByCountryPolicy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.requestRestrictedUntilTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "isCodeEmpty", 
    "isConfirmationCodeDeactivated", 
    "isConfirmationCodeExpired", 
    "isConfirmationCodeIncorrect", 
    "isFormInvalid", 
    "isInvalidChoice", 
    "isSpaGenericConflict", 
    "isSpaWeakPassword"
  ], 
  "bases": [
    "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse"
  ]
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse.isCodeEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeDeactivated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeExpired

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeIncorrect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse.isFormInvalid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse.isInvalidChoice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse.isSpaGenericConflict

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse.isSpaWeakPassword

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "isBanned", 
    "isInvalid", 
    "isMaxLength", 
    "isMinLength", 
    "isOccupied", 
    "spaId", 
    "suggestions"
  ], 
  "bases": [
    "gui.platform.base.response.PlatformResponse"
  ]
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse.isInvalid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse.isMaxLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse.isMinLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse.isOccupied

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse.spaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse"
}

### gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse.suggestions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.wgnp.demo_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.demo_account.response.PlatformResponse._create (Runtime class dictionary)
- gui.platform.wgnp.demo_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.demo_account.response.PlatformResponse._isError (Runtime class dictionary)
- gui.platform.wgnp.demo_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.demo_account.response.PlatformResponse.createAuthorizationError (Runtime class dictionary)
- gui.platform.wgnp.demo_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.demo_account.response.PlatformResponse.createError (Runtime class dictionary)
- gui.platform.wgnp.demo_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.demo_account.response.PlatformResponse.createHttpError (Runtime class dictionary)
- gui.platform.wgnp.demo_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.demo_account.response.PlatformResponse.createPowNotSolved (Runtime class dictionary)
- gui.platform.wgnp.demo_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.demo_account.response.PlatformResponse.createRequestCanceled (Runtime class dictionary)
- gui.platform.wgnp.demo_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.demo_account.response.PlatformResponse.createRequestDestroyed (Runtime class dictionary)
- gui.platform.wgnp.demo_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.demo_account.response.PlatformResponse.createRequestTimeout (Runtime class dictionary)
- gui.platform.wgnp.demo_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.demo_account.response.PlatformResponse.createServiceDisabled (Runtime class dictionary)
- gui.platform.wgnp.demo_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.demo_account.response.PlatformResponse.createServiceNotStarted (Runtime class dictionary)
- gui.platform.wgnp.demo_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.demo_account.response.PlatformResponse.createSuccess (Runtime class dictionary)
- gui.platform.wgnp.demo_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.demo_account.response.PlatformResponse.createUnexpectedError (Runtime class dictionary)
- gui.platform.wgnp.demo_account.response.PlatformResponse — DECLARES_METHOD → gui.platform.wgnp.demo_account.response.PlatformResponse.getData (Runtime class dictionary)
- gui.platform.wgnp.demo_account.response.PlatformResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.PlatformResponse.isCreated (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.PlatformResponse — INHERITS → gui.shared.utils.requesters.abstract.Response (Runtime class __bases__)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isAuthTokenDenied (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isAuthTokenExpired (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isCostEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isCostInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isCurrencyBanned (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isFreeCostUnavailable (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isGameEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isGameInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isNEGold (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isNameEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isNameExists (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isNameForbidden (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isNameInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isNameMaxLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isNameMinLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isNeedNicknameStatusCheck (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isRequestTimeout (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isTimeout (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse.isViaMaxLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccChangeNicknameResponse — INHERITS → gui.platform.base.response.PlatformResponse (Runtime class __bases__)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse.isAccountAlreadyHasLogin (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse.isLoginAlreadyTaken (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse — INHERITS → gui.platform.base.response.PlatformResponse (Runtime class __bases__)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isCredentialsNotFound (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isLoginEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isLoginInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isLoginMaxLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isLoginMinLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isPasswordEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isPasswordInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isPasswordMaxLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isPasswordMinLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isPasswordWeak (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isRequestLimitExceeded (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.isRestrictedByCountryPolicy (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse.requestRestrictedUntilTime (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsAddResponse — INHERITS → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse (Runtime class __bases__)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse.isCodeEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeDeactivated (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeExpired (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeIncorrect (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse.isFormInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse.isInvalidChoice (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse.isSpaGenericConflict (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse.isSpaWeakPassword (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsConfirmResponse — INHERITS → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse (Runtime class __bases__)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse.isBanned (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse.isInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse.isMaxLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse.isMinLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse.isOccupied (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse.spaId (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse.suggestions (Runtime property descriptor)
- gui.platform.wgnp.demo_account.response.WGNPDemoAccValidateNicknameResponse — INHERITS → gui.platform.base.response.PlatformResponse (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:35Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 70 relationships.
