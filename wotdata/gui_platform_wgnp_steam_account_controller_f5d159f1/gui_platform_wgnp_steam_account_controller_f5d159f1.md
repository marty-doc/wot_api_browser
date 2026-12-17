# gui.platform.wgnp.steam_account.controller runtime API

- Module: gui.platform.wgnp.steam_account.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:39Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### gui.platform.wgnp.steam_account.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AddEmailParams", 
    "AsyncReturn", 
    "ConfirmEmailParams", 
    "DEFAULT_CONTEXT", 
    "EMAIL_CONFIRMATION_TOKEN_NAME", 
    "EmailStatusParams", 
    "IWGNPSteamAccRequestController", 
    "StatusTypes", 
    "StatusesMixin", 
    "SteamAccEmailStatus", 
    "WGNPRequestController", 
    "WGNPSteamAccRequestController", 
    "createEmailStatusFromResponse", 
    "time", 
    "typing", 
    "wg_async"
  ]
}

### gui.platform.wgnp.steam_account.controller.AddEmailParams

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

### gui.platform.wgnp.steam_account.controller.AsyncReturn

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

### gui.platform.wgnp.steam_account.controller.ConfirmEmailParams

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

### gui.platform.wgnp.steam_account.controller.DEFAULT_CONTEXT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.platform.wgnp.steam_account.controller.EMAIL_CONFIRMATION_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.platform.wgnp.steam_account.controller.EmailStatusParams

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

### gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addEmail", 
    "confirmEmail", 
    "emailAddedTime", 
    "getEmailStatus", 
    "statusEvents"
  ], 
  "bases": [
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

### gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController.addEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController", 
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

### gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController.confirmEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController", 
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

### gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController.emailAddedTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController"
}

### gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController.getEmailStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController", 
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

### gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController.statusEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController"
}

### gui.platform.wgnp.steam_account.controller.StatusTypes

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

### gui.platform.wgnp.steam_account.controller.StatusesMixin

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

### gui.platform.wgnp.steam_account.controller.StatusesMixin._checkIsEnabled

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.StatusesMixin", 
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

### gui.platform.wgnp.steam_account.controller.StatusesMixin._checkStatusTokens

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.StatusesMixin", 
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

### gui.platform.wgnp.steam_account.controller.StatusesMixin._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.StatusesMixin", 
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

### gui.platform.wgnp.steam_account.controller.StatusesMixin._getStatusTokensSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.StatusesMixin", 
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

### gui.platform.wgnp.steam_account.controller.StatusesMixin._onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.StatusesMixin", 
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

### gui.platform.wgnp.steam_account.controller.StatusesMixin._onServerSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.StatusesMixin", 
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

### gui.platform.wgnp.steam_account.controller.StatusesMixin._processStatusTokens

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.StatusesMixin", 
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

### gui.platform.wgnp.steam_account.controller.StatusesMixin._serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.controller.StatusesMixin"
}

### gui.platform.wgnp.steam_account.controller.StatusesMixin._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.StatusesMixin", 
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

### gui.platform.wgnp.steam_account.controller.StatusesMixin._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.StatusesMixin", 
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

### gui.platform.wgnp.steam_account.controller.StatusesMixin._updateStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.StatusesMixin", 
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

### gui.platform.wgnp.steam_account.controller.StatusesMixin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.StatusesMixin", 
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

### gui.platform.wgnp.steam_account.controller.StatusesMixin.getCurrentStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.StatusesMixin", 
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

### gui.platform.wgnp.steam_account.controller.StatusesMixin.statusEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.controller.StatusesMixin"
}

### gui.platform.wgnp.steam_account.controller.SteamAccEmailStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "email"
  ], 
  "bases": [
    "gui.platform.base.statuses.status.Status"
  ]
}

### gui.platform.wgnp.steam_account.controller.SteamAccEmailStatus.email

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.controller.SteamAccEmailStatus"
}

### gui.platform.wgnp.steam_account.controller.WGNPRequestController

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

### gui.platform.wgnp.steam_account.controller.WGNPRequestController._request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.WGNPRequestController", 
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

### gui.platform.wgnp.steam_account.controller.WGNPRequestController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.controller.WGNPRequestController"
}

### gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getStatusTokensSettings", 
    "addEmail", 
    "confirmEmail", 
    "emailAddedTime", 
    "getEmailStatus"
  ], 
  "bases": [
    "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
    "gui.platform.wgnp.base.controller.WGNPRequestController", 
    "skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController"
  ]
}

### gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController._getStatusTokensSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/wgnp/steam_account/controller.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController.addEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController", 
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

### gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController.confirmEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController", 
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

### gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController.emailAddedTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController"
}

### gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController.getEmailStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController", 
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

### gui.platform.wgnp.steam_account.controller.createEmailStatusFromResponse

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
    "filename": "scripts/client/gui/platform/wgnp/steam_account/statuses.py", 
    "first_line": 18, 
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

- gui.platform.wgnp.steam_account.controller.AddEmailParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.steam_account.controller.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.platform.wgnp.steam_account.controller.ConfirmEmailParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.steam_account.controller.EmailStatusParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController.addEmail (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController.confirmEmail (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController.getEmailStatus (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController.emailAddedTime (Runtime property descriptor)
- gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController.statusEvents (Runtime property descriptor)
- gui.platform.wgnp.steam_account.controller.IWGNPSteamAccRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.steam_account.controller.StatusTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.platform.wgnp.steam_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.StatusesMixin._checkIsEnabled (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.StatusesMixin._checkStatusTokens (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.StatusesMixin._getStatus (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.StatusesMixin._getStatusTokensSettings (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.StatusesMixin._onClientUpdated (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.StatusesMixin._onServerSettingsChanged (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.StatusesMixin._processStatusTokens (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.StatusesMixin._start (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.StatusesMixin._stop (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.StatusesMixin._updateStatus (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.StatusesMixin.fini (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.StatusesMixin.getCurrentStatus (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.StatusesMixin — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.controller.StatusesMixin._serverSettings (Runtime property descriptor)
- gui.platform.wgnp.steam_account.controller.StatusesMixin — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.controller.StatusesMixin.statusEvents (Runtime property descriptor)
- gui.platform.wgnp.steam_account.controller.StatusesMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.wgnp.steam_account.controller.SteamAccEmailStatus — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.controller.SteamAccEmailStatus.email (Runtime property descriptor)
- gui.platform.wgnp.steam_account.controller.SteamAccEmailStatus — INHERITS → gui.platform.base.statuses.status.Status (Runtime class __bases__)
- gui.platform.wgnp.steam_account.controller.WGNPRequestController — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.WGNPRequestController._request (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.WGNPRequestController — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.controller.WGNPRequestController.settings (Runtime property descriptor)
- gui.platform.wgnp.steam_account.controller.WGNPRequestController — INHERITS → gui.platform.base.controller.PlatformRequestController (Runtime class __bases__)
- gui.platform.wgnp.steam_account.controller.WGNPRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController._getStatusTokensSettings (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController.addEmail (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController.confirmEmail (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController — DECLARES_METHOD → gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController.getEmailStatus (Runtime class dictionary)
- gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController.emailAddedTime (Runtime property descriptor)
- gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController — INHERITS → gui.platform.base.statuses.controller_mixin.StatusesMixin (Runtime class __bases__)
- gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController — INHERITS → gui.platform.wgnp.base.controller.WGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.steam_account.controller.WGNPSteamAccRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController (Runtime class __bases__)
- gui.platform.wgnp.steam_account.controller — IMPORTS → time (Runtime module namespace reference)
- gui.platform.wgnp.steam_account.controller — IMPORTS → typing (Runtime module namespace reference)
- gui.platform.wgnp.steam_account.controller — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:39Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 43 relationships.
