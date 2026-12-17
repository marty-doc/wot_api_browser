# gui.platform.wgnp.demo_account.controller runtime API

- Module: gui.platform.wgnp.demo_account.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:34Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### gui.platform.wgnp.demo_account.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "AddCredentialsParams", 
    "AsyncReturn", 
    "ChangeNicknameParams", 
    "ConfirmCredentialsParams", 
    "CredentialsStatusParams", 
    "DEFAULT_CONTEXT", 
    "DemoAccCredentialsStatus", 
    "DemoAccNicknameStatus", 
    "EMAIL_CONFIRMATION_TOKEN_NAME", 
    "IWGNPDemoAccRequestController", 
    "NICKNAME_CONTEXT", 
    "NicknameStatusParams", 
    "StatusTypes", 
    "StatusesMixin", 
    "ValidateNicknameParams", 
    "WGNPDemoAccRequestController", 
    "WGNPRequestController", 
    "createCredentialStatusFromResponse", 
    "createCredentialsConfirmationStatus", 
    "createNicknameStatusFromResponse", 
    "time", 
    "typing", 
    "wg_async"
  ]
}

### gui.platform.wgnp.demo_account.controller.AddCredentialsParams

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

### gui.platform.wgnp.demo_account.controller.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.platform.wgnp.demo_account.controller.ChangeNicknameParams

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

### gui.platform.wgnp.demo_account.controller.ConfirmCredentialsParams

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

### gui.platform.wgnp.demo_account.controller.CredentialsStatusParams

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

### gui.platform.wgnp.demo_account.controller.DEFAULT_CONTEXT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isSpaWeakPassword", 
    "login"
  ], 
  "bases": [
    "gui.platform.base.statuses.status.Status"
  ]
}

### gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus.isSpaWeakPassword

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus"
}

### gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus.login

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus"
}

### gui.platform.wgnp.demo_account.controller.DemoAccNicknameStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "cost"
  ], 
  "bases": [
    "gui.platform.base.statuses.status.Status"
  ]
}

### gui.platform.wgnp.demo_account.controller.DemoAccNicknameStatus.cost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.DemoAccNicknameStatus"
}

### gui.platform.wgnp.demo_account.controller.EMAIL_CONFIRMATION_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addCredentials", 
    "changeNickname", 
    "confirmCredentials", 
    "credentialsAddedTime", 
    "getCredentialsStatus", 
    "getCurrentStatus", 
    "getNicknameStatus", 
    "statusEvents", 
    "validateNickname"
  ], 
  "bases": [
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.addCredentials

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.changeNickname

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.confirmCredentials

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.credentialsAddedTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController"
}

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.getCredentialsStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.getCurrentStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default_ctx>"
    ], 
    "filename": "scripts/client/skeletons/gui/platform/wgnp_controllers.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.getNicknameStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.statusEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController"
}

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.validateNickname

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.wgnp.demo_account.controller.NICKNAME_CONTEXT

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.platform.wgnp.demo_account.controller.NicknameStatusParams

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

### gui.platform.wgnp.demo_account.controller.StatusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ADDED", 
    "ADD_NEEDED", 
    "CONFIRMATION_SENT", 
    "CONFIRMED", 
    "PROCESSING", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.platform.wgnp.demo_account.controller.StatusesMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "DEFAULT_STATUS", 
    "_checkIsEnabled", 
    "_checkStatusTokens", 
    "_getStatus", 
    "_getStatusTokensSettings", 
    "_onClientUpdated", 
    "_onServerSettingsChanged", 
    "_processStatusTokens", 
    "_serverSettings", 
    "_start", 
    "_stop", 
    "_updateStatus", 
    "fini", 
    "getCurrentStatus", 
    "itemsCache", 
    "lobbyContext", 
    "statusEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.wgnp.demo_account.controller.StatusesMixin._checkIsEnabled

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.controller.StatusesMixin._checkStatusTokens

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.wgnp.demo_account.controller.StatusesMixin._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default_ctx>"
    ], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.controller.StatusesMixin._getStatusTokensSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.controller.StatusesMixin._onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.controller.StatusesMixin._onServerSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.controller.StatusesMixin._processStatusTokens

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "validator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.controller.StatusesMixin._serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin"
}

### gui.platform.wgnp.demo_account.controller.StatusesMixin._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.controller.StatusesMixin._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.controller.StatusesMixin._updateStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "status", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default_ctx>"
    ], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.controller.StatusesMixin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.controller.StatusesMixin.getCurrentStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default_ctx>"
    ], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.controller.StatusesMixin.statusEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin"
}

### gui.platform.wgnp.demo_account.controller.ValidateNicknameParams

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

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_checkIsEnabled", 
    "_getStatusTokensSettings", 
    "_renameRequest", 
    "addCredentials", 
    "changeNickname", 
    "confirmCredentials", 
    "credentialsAddedTime", 
    "getCredentialsStatus", 
    "getNicknameStatus", 
    "validateNickname"
  ], 
  "bases": [
    "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
    "gui.platform.wgnp.base.controller.WGNPRequestController", 
    "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController"
  ]
}

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController._checkIsEnabled

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/wgnp/demo_account/controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController._getStatusTokensSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/wgnp/demo_account/controller.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController._renameRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.addCredentials

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.changeNickname

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.confirmCredentials

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.credentialsAddedTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController"
}

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.getCredentialsStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.getNicknameStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.validateNickname

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.wgnp.demo_account.controller.WGNPRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_request", 
    "lobbyContext", 
    "settings"
  ], 
  "bases": [
    "gui.platform.base.controller.PlatformRequestController", 
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

### gui.platform.wgnp.demo_account.controller.WGNPRequestController._request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.wgnp.demo_account.controller.WGNPRequestController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPRequestController"
}

### gui.platform.wgnp.demo_account.controller.createCredentialStatusFromResponse

- Kind: function
- Signature: (response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/wgnp/demo_account/statuses.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.controller.createCredentialsConfirmationStatus

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/wgnp/demo_account/statuses.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.controller.createNicknameStatusFromResponse

- Kind: function
- Signature: (response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/wgnp/demo_account/statuses.py", 
    "first_line": 67, 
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

- gui.platform.wgnp.demo_account.controller.AddCredentialsParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.ChangeNicknameParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.ConfirmCredentialsParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.CredentialsStatusParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus.isSpaWeakPassword (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus.login (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus — INHERITS → gui.platform.base.statuses.status.Status (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.DemoAccNicknameStatus — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.controller.DemoAccNicknameStatus.cost (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.DemoAccNicknameStatus — INHERITS → gui.platform.base.statuses.status.Status (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.addCredentials (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.changeNickname (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.confirmCredentials (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.getCredentialsStatus (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.getCurrentStatus (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.getNicknameStatus (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.validateNickname (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.credentialsAddedTime (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.statusEvents (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.NicknameStatusParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.StatusTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.StatusesMixin._checkIsEnabled (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.StatusesMixin._checkStatusTokens (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.StatusesMixin._getStatus (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.StatusesMixin._getStatusTokensSettings (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.StatusesMixin._onClientUpdated (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.StatusesMixin._onServerSettingsChanged (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.StatusesMixin._processStatusTokens (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.StatusesMixin._start (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.StatusesMixin._stop (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.StatusesMixin._updateStatus (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.StatusesMixin.fini (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.StatusesMixin.getCurrentStatus (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.controller.StatusesMixin._serverSettings (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.StatusesMixin — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.controller.StatusesMixin.statusEvents (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.StatusesMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.ValidateNicknameParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController._checkIsEnabled (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController._getStatusTokensSettings (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController._renameRequest (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.addCredentials (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.changeNickname (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.confirmCredentials (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.getCredentialsStatus (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.getNicknameStatus (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.validateNickname (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.credentialsAddedTime (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController — INHERITS → gui.platform.base.statuses.controller_mixin.StatusesMixin (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController — INHERITS → gui.platform.wgnp.base.controller.WGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.WGNPRequestController — DECLARES_METHOD → gui.platform.wgnp.demo_account.controller.WGNPRequestController._request (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPRequestController — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.controller.WGNPRequestController.settings (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.WGNPRequestController — INHERITS → gui.platform.base.controller.PlatformRequestController (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.WGNPRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller — IMPORTS → time (Runtime module namespace reference)
- gui.platform.wgnp.demo_account.controller — IMPORTS → typing (Runtime module namespace reference)
- gui.platform.wgnp.demo_account.controller — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:34Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 58 relationships.
