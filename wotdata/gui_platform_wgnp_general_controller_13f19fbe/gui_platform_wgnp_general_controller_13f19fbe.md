# gui.platform.wgnp.general.controller runtime API

- Module: gui.platform.wgnp.general.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:37Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.platform.wgnp.general.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACCOUNT_COUNTRY_CONTEXT", 
    "AccountCountryParams", 
    "AsyncReturn", 
    "GeneralAccountCountryStatus", 
    "IWGNPGeneralRequestController", 
    "StatusesMixin", 
    "WGNPGeneralRequestController", 
    "WGNPRequestController", 
    "createAccountCountryStatusFromResponse", 
    "typing", 
    "wg_async"
  ]
}

### gui.platform.wgnp.general.controller.ACCOUNT_COUNTRY_CONTEXT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.platform.wgnp.general.controller.AccountCountryParams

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

### gui.platform.wgnp.general.controller.AsyncReturn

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

### gui.platform.wgnp.general.controller.GeneralAccountCountryStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "country"
  ], 
  "bases": [
    "gui.platform.base.statuses.status.Status"
  ]
}

### gui.platform.wgnp.general.controller.GeneralAccountCountryStatus.country

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.general.controller.GeneralAccountCountryStatus"
}

### gui.platform.wgnp.general.controller.IWGNPGeneralRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getAccountCountry"
  ], 
  "bases": [
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

### gui.platform.wgnp.general.controller.IWGNPGeneralRequestController.getAccountCountry

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.IWGNPGeneralRequestController", 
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

### gui.platform.wgnp.general.controller.StatusesMixin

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

### gui.platform.wgnp.general.controller.StatusesMixin._checkIsEnabled

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin", 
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

### gui.platform.wgnp.general.controller.StatusesMixin._checkStatusTokens

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin", 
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

### gui.platform.wgnp.general.controller.StatusesMixin._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin", 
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

### gui.platform.wgnp.general.controller.StatusesMixin._getStatusTokensSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin", 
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

### gui.platform.wgnp.general.controller.StatusesMixin._onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin", 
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

### gui.platform.wgnp.general.controller.StatusesMixin._onServerSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin", 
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

### gui.platform.wgnp.general.controller.StatusesMixin._processStatusTokens

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin", 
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

### gui.platform.wgnp.general.controller.StatusesMixin._serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

### gui.platform.wgnp.general.controller.StatusesMixin._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin", 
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

### gui.platform.wgnp.general.controller.StatusesMixin._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin", 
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

### gui.platform.wgnp.general.controller.StatusesMixin._updateStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin", 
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

### gui.platform.wgnp.general.controller.StatusesMixin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin", 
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

### gui.platform.wgnp.general.controller.StatusesMixin.getCurrentStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin", 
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

### gui.platform.wgnp.general.controller.StatusesMixin.statusEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

### gui.platform.wgnp.general.controller.WGNPGeneralRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getAccountCountry"
  ], 
  "bases": [
    "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
    "gui.platform.wgnp.base.controller.WGNPRequestController", 
    "skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController"
  ]
}

### gui.platform.wgnp.general.controller.WGNPGeneralRequestController.getAccountCountry

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.WGNPGeneralRequestController", 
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

### gui.platform.wgnp.general.controller.WGNPRequestController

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

### gui.platform.wgnp.general.controller.WGNPRequestController._request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.WGNPRequestController", 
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

### gui.platform.wgnp.general.controller.WGNPRequestController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.general.controller.WGNPRequestController"
}

### gui.platform.wgnp.general.controller.createAccountCountryStatusFromResponse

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
    "filename": "scripts/client/gui/platform/wgnp/general/statuses.py", 
    "first_line": 19, 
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

- gui.platform.wgnp.general.controller.AccountCountryParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.general.controller.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.platform.wgnp.general.controller.GeneralAccountCountryStatus — DECLARES_PROPERTY → gui.platform.wgnp.general.controller.GeneralAccountCountryStatus.country (Runtime property descriptor)
- gui.platform.wgnp.general.controller.GeneralAccountCountryStatus — INHERITS → gui.platform.base.statuses.status.Status (Runtime class __bases__)
- gui.platform.wgnp.general.controller.IWGNPGeneralRequestController — DECLARES_METHOD → gui.platform.wgnp.general.controller.IWGNPGeneralRequestController.getAccountCountry (Runtime class dictionary)
- gui.platform.wgnp.general.controller.IWGNPGeneralRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._checkIsEnabled (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._checkStatusTokens (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._getStatus (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._getStatusTokensSettings (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._onClientUpdated (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._onServerSettingsChanged (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._processStatusTokens (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._start (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._stop (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._updateStatus (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin.fini (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin.getCurrentStatus (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_PROPERTY → gui.platform.wgnp.general.controller.StatusesMixin._serverSettings (Runtime property descriptor)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_PROPERTY → gui.platform.wgnp.general.controller.StatusesMixin.statusEvents (Runtime property descriptor)
- gui.platform.wgnp.general.controller.StatusesMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.wgnp.general.controller.WGNPGeneralRequestController — DECLARES_METHOD → gui.platform.wgnp.general.controller.WGNPGeneralRequestController.getAccountCountry (Runtime class dictionary)
- gui.platform.wgnp.general.controller.WGNPGeneralRequestController — INHERITS → gui.platform.base.statuses.controller_mixin.StatusesMixin (Runtime class __bases__)
- gui.platform.wgnp.general.controller.WGNPGeneralRequestController — INHERITS → gui.platform.wgnp.base.controller.WGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.general.controller.WGNPGeneralRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController (Runtime class __bases__)
- gui.platform.wgnp.general.controller.WGNPRequestController — DECLARES_METHOD → gui.platform.wgnp.general.controller.WGNPRequestController._request (Runtime class dictionary)
- gui.platform.wgnp.general.controller.WGNPRequestController — DECLARES_PROPERTY → gui.platform.wgnp.general.controller.WGNPRequestController.settings (Runtime property descriptor)
- gui.platform.wgnp.general.controller.WGNPRequestController — INHERITS → gui.platform.base.controller.PlatformRequestController (Runtime class __bases__)
- gui.platform.wgnp.general.controller.WGNPRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.general.controller — IMPORTS → typing (Runtime module namespace reference)
- gui.platform.wgnp.general.controller — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:37Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 31 relationships.
