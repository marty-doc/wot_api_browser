# gui.platform.wgnp.demo_account.request runtime API

- Module: gui.platform.wgnp.demo_account.request
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:35Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### gui.platform.wgnp.demo_account.request

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AddCredentialsParams", 
    "ChangeNicknameParams", 
    "ConfirmCredentialsParams", 
    "ContentType", 
    "CredentialsStatusParams", 
    "NicknameStatusParams", 
    "Params", 
    "ValidateNicknameParams", 
    "WGNPDemoAccChangeNicknameResponse", 
    "WGNPDemoAccCredentialsAddResponse", 
    "WGNPDemoAccCredentialsConfirmResponse", 
    "WGNPDemoAccValidateNicknameResponse", 
    "WG_GAMES"
  ]
}

### gui.platform.wgnp.demo_account.request.AddCredentialsParams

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

### gui.platform.wgnp.demo_account.request.ChangeNicknameParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "headers", 
    "method", 
    "postData", 
    "response", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

### gui.platform.wgnp.demo_account.request.ConfirmCredentialsParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "headers", 
    "method", 
    "postData", 
    "response", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

### gui.platform.wgnp.demo_account.request.ContentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.platform.wgnp.demo_account.request.CredentialsStatusParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "method", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

### gui.platform.wgnp.demo_account.request.NicknameStatusParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "method", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

### gui.platform.wgnp.demo_account.request.Params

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

### gui.platform.wgnp.demo_account.request.Params._addHost

- Kind: method
- Signature: (self, host, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.request.Params", 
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

### gui.platform.wgnp.demo_account.request.Params._prepareHeaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.request.Params", 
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

### gui.platform.wgnp.demo_account.request.Params._prepareUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.request.Params", 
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

### gui.platform.wgnp.demo_account.request.Params.encodePostData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.request.Params", 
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

### gui.platform.wgnp.demo_account.request.Params.getHash

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.request.Params", 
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

### gui.platform.wgnp.demo_account.request.ValidateNicknameParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addUserAgentHeader", 
    "auth", 
    "headers", 
    "method", 
    "postData", 
    "response", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse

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

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isAuthTokenDenied

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isAuthTokenExpired

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isCostEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isCostInvalid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isCurrencyBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isFreeCostUnavailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isGameEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isGameInvalid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNEGold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameInvalid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameMaxLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameMinLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNeedNicknameStatusCheck

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isRequestTimeout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isTimeout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isViaMaxLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse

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

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isCredentialsNotFound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isLoginEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isLoginInvalid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isLoginMaxLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isLoginMinLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordInvalid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordMaxLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordMinLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordWeak

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isRequestLimitExceeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isRestrictedByCountryPolicy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.requestRestrictedUntilTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse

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

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isCodeEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeDeactivated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeExpired

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeIncorrect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isFormInvalid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isInvalidChoice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isSpaGenericConflict

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isSpaWeakPassword

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse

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

### gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isInvalid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isMaxLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isMinLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isOccupied

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.spaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.suggestions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse"
}

### gui.platform.wgnp.demo_account.request.WG_GAMES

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

- gui.platform.wgnp.demo_account.request.AddCredentialsParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.ChangeNicknameParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.ConfirmCredentialsParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.ContentType — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.ContentType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.CredentialsStatusParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.NicknameStatusParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.Params — DECLARES_METHOD → gui.platform.wgnp.demo_account.request.Params._addHost (Runtime class dictionary)
- gui.platform.wgnp.demo_account.request.Params — DECLARES_METHOD → gui.platform.wgnp.demo_account.request.Params._prepareHeaders (Runtime class dictionary)
- gui.platform.wgnp.demo_account.request.Params — DECLARES_METHOD → gui.platform.wgnp.demo_account.request.Params._prepareUrl (Runtime class dictionary)
- gui.platform.wgnp.demo_account.request.Params — DECLARES_METHOD → gui.platform.wgnp.demo_account.request.Params.encodePostData (Runtime class dictionary)
- gui.platform.wgnp.demo_account.request.Params — DECLARES_METHOD → gui.platform.wgnp.demo_account.request.Params.getHash (Runtime class dictionary)
- gui.platform.wgnp.demo_account.request.Params — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.ValidateNicknameParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isAuthTokenDenied (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isAuthTokenExpired (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isCostEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isCostInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isCurrencyBanned (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isFreeCostUnavailable (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isGameEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isGameInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNEGold (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameExists (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameForbidden (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameMaxLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameMinLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNeedNicknameStatusCheck (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isRequestTimeout (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isTimeout (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isViaMaxLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse — INHERITS → gui.platform.base.response.PlatformResponse (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isCredentialsNotFound (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isLoginEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isLoginInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isLoginMaxLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isLoginMinLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordMaxLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordMinLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordWeak (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isRequestLimitExceeded (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isRestrictedByCountryPolicy (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.requestRestrictedUntilTime (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse — INHERITS → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isCodeEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeDeactivated (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeExpired (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeIncorrect (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isFormInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isInvalidChoice (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isSpaGenericConflict (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isSpaWeakPassword (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse — INHERITS → gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isBanned (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isMaxLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isMinLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isOccupied (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.spaId (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.suggestions (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse — INHERITS → gui.platform.base.response.PlatformResponse (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:35Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 65 relationships.
