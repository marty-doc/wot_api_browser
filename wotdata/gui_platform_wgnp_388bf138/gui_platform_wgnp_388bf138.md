# gui.platform.wgnp runtime API

- Module: gui.platform.wgnp
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:32Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### gui.platform.wgnp

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "IWGNPDemoAccRequestController", 
    "IWGNPGeneralRequestController", 
    "IWGNPSteamAccRequestController", 
    "WGNPDemoAccRequestController", 
    "WGNPGeneralRequestController", 
    "WGNPSteamAccRequestController", 
    "base", 
    "demo_account", 
    "general", 
    "getWGNPRequestControllers", 
    "steam_account", 
    "typing"
  ]
}

### gui.platform.wgnp.IWGNPDemoAccRequestController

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

### gui.platform.wgnp.IWGNPDemoAccRequestController.addCredentials

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController", 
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

### gui.platform.wgnp.IWGNPDemoAccRequestController.changeNickname

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController", 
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

### gui.platform.wgnp.IWGNPDemoAccRequestController.confirmCredentials

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController", 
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

### gui.platform.wgnp.IWGNPDemoAccRequestController.credentialsAddedTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController"
}

### gui.platform.wgnp.IWGNPDemoAccRequestController.getCredentialsStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController", 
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

### gui.platform.wgnp.IWGNPDemoAccRequestController.getCurrentStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController", 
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

### gui.platform.wgnp.IWGNPDemoAccRequestController.getNicknameStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController", 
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

### gui.platform.wgnp.IWGNPDemoAccRequestController.statusEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController"
}

### gui.platform.wgnp.IWGNPDemoAccRequestController.validateNickname

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController", 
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

### gui.platform.wgnp.IWGNPGeneralRequestController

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

### gui.platform.wgnp.IWGNPGeneralRequestController.getAccountCountry

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.IWGNPGeneralRequestController", 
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

### gui.platform.wgnp.IWGNPSteamAccRequestController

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

### gui.platform.wgnp.IWGNPSteamAccRequestController.addEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.IWGNPSteamAccRequestController", 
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

### gui.platform.wgnp.IWGNPSteamAccRequestController.confirmEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.IWGNPSteamAccRequestController", 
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

### gui.platform.wgnp.IWGNPSteamAccRequestController.emailAddedTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.IWGNPSteamAccRequestController"
}

### gui.platform.wgnp.IWGNPSteamAccRequestController.getEmailStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.IWGNPSteamAccRequestController", 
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

### gui.platform.wgnp.IWGNPSteamAccRequestController.statusEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.IWGNPSteamAccRequestController"
}

### gui.platform.wgnp.WGNPDemoAccRequestController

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

### gui.platform.wgnp.WGNPDemoAccRequestController._checkIsEnabled

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController", 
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

### gui.platform.wgnp.WGNPDemoAccRequestController._getStatusTokensSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController", 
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

### gui.platform.wgnp.WGNPDemoAccRequestController._renameRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController", 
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

### gui.platform.wgnp.WGNPDemoAccRequestController.addCredentials

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController", 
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

### gui.platform.wgnp.WGNPDemoAccRequestController.changeNickname

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController", 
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

### gui.platform.wgnp.WGNPDemoAccRequestController.confirmCredentials

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController", 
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

### gui.platform.wgnp.WGNPDemoAccRequestController.credentialsAddedTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController"
}

### gui.platform.wgnp.WGNPDemoAccRequestController.getCredentialsStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController", 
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

### gui.platform.wgnp.WGNPDemoAccRequestController.getNicknameStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController", 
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

### gui.platform.wgnp.WGNPDemoAccRequestController.validateNickname

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController", 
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

### gui.platform.wgnp.WGNPGeneralRequestController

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

### gui.platform.wgnp.WGNPGeneralRequestController.getAccountCountry

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.WGNPGeneralRequestController", 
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

### gui.platform.wgnp.WGNPSteamAccRequestController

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

### gui.platform.wgnp.WGNPSteamAccRequestController._getStatusTokensSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.WGNPSteamAccRequestController", 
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

### gui.platform.wgnp.WGNPSteamAccRequestController.addEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.WGNPSteamAccRequestController", 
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

### gui.platform.wgnp.WGNPSteamAccRequestController.confirmEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.WGNPSteamAccRequestController", 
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

### gui.platform.wgnp.WGNPSteamAccRequestController.emailAddedTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.WGNPSteamAccRequestController"
}

### gui.platform.wgnp.WGNPSteamAccRequestController.getEmailStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.WGNPSteamAccRequestController", 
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

### gui.platform.wgnp.getWGNPRequestControllers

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
    "filename": "scripts/client/gui/platform/wgnp/__init__.py", 
    "first_line": 15, 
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

- gui.platform.wgnp.IWGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.IWGNPDemoAccRequestController.addCredentials (Runtime class dictionary)
- gui.platform.wgnp.IWGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.IWGNPDemoAccRequestController.changeNickname (Runtime class dictionary)
- gui.platform.wgnp.IWGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.IWGNPDemoAccRequestController.confirmCredentials (Runtime class dictionary)
- gui.platform.wgnp.IWGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.IWGNPDemoAccRequestController.getCredentialsStatus (Runtime class dictionary)
- gui.platform.wgnp.IWGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.IWGNPDemoAccRequestController.getCurrentStatus (Runtime class dictionary)
- gui.platform.wgnp.IWGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.IWGNPDemoAccRequestController.getNicknameStatus (Runtime class dictionary)
- gui.platform.wgnp.IWGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.IWGNPDemoAccRequestController.validateNickname (Runtime class dictionary)
- gui.platform.wgnp.IWGNPDemoAccRequestController — DECLARES_PROPERTY → gui.platform.wgnp.IWGNPDemoAccRequestController.credentialsAddedTime (Runtime property descriptor)
- gui.platform.wgnp.IWGNPDemoAccRequestController — DECLARES_PROPERTY → gui.platform.wgnp.IWGNPDemoAccRequestController.statusEvents (Runtime property descriptor)
- gui.platform.wgnp.IWGNPDemoAccRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.IWGNPGeneralRequestController — DECLARES_METHOD → gui.platform.wgnp.IWGNPGeneralRequestController.getAccountCountry (Runtime class dictionary)
- gui.platform.wgnp.IWGNPGeneralRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.IWGNPSteamAccRequestController — DECLARES_METHOD → gui.platform.wgnp.IWGNPSteamAccRequestController.addEmail (Runtime class dictionary)
- gui.platform.wgnp.IWGNPSteamAccRequestController — DECLARES_METHOD → gui.platform.wgnp.IWGNPSteamAccRequestController.confirmEmail (Runtime class dictionary)
- gui.platform.wgnp.IWGNPSteamAccRequestController — DECLARES_METHOD → gui.platform.wgnp.IWGNPSteamAccRequestController.getEmailStatus (Runtime class dictionary)
- gui.platform.wgnp.IWGNPSteamAccRequestController — DECLARES_PROPERTY → gui.platform.wgnp.IWGNPSteamAccRequestController.emailAddedTime (Runtime property descriptor)
- gui.platform.wgnp.IWGNPSteamAccRequestController — DECLARES_PROPERTY → gui.platform.wgnp.IWGNPSteamAccRequestController.statusEvents (Runtime property descriptor)
- gui.platform.wgnp.IWGNPSteamAccRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.WGNPDemoAccRequestController._checkIsEnabled (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.WGNPDemoAccRequestController._getStatusTokensSettings (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.WGNPDemoAccRequestController._renameRequest (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.WGNPDemoAccRequestController.addCredentials (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.WGNPDemoAccRequestController.changeNickname (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.WGNPDemoAccRequestController.confirmCredentials (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.WGNPDemoAccRequestController.getCredentialsStatus (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.WGNPDemoAccRequestController.getNicknameStatus (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController — DECLARES_METHOD → gui.platform.wgnp.WGNPDemoAccRequestController.validateNickname (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController — DECLARES_PROPERTY → gui.platform.wgnp.WGNPDemoAccRequestController.credentialsAddedTime (Runtime property descriptor)
- gui.platform.wgnp.WGNPDemoAccRequestController — INHERITS → gui.platform.base.statuses.controller_mixin.StatusesMixin (Runtime class __bases__)
- gui.platform.wgnp.WGNPDemoAccRequestController — INHERITS → gui.platform.wgnp.base.controller.WGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.WGNPDemoAccRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController (Runtime class __bases__)
- gui.platform.wgnp.WGNPGeneralRequestController — DECLARES_METHOD → gui.platform.wgnp.WGNPGeneralRequestController.getAccountCountry (Runtime class dictionary)
- gui.platform.wgnp.WGNPGeneralRequestController — INHERITS → gui.platform.base.statuses.controller_mixin.StatusesMixin (Runtime class __bases__)
- gui.platform.wgnp.WGNPGeneralRequestController — INHERITS → gui.platform.wgnp.base.controller.WGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.WGNPGeneralRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController (Runtime class __bases__)
- gui.platform.wgnp.WGNPSteamAccRequestController — DECLARES_METHOD → gui.platform.wgnp.WGNPSteamAccRequestController._getStatusTokensSettings (Runtime class dictionary)
- gui.platform.wgnp.WGNPSteamAccRequestController — DECLARES_METHOD → gui.platform.wgnp.WGNPSteamAccRequestController.addEmail (Runtime class dictionary)
- gui.platform.wgnp.WGNPSteamAccRequestController — DECLARES_METHOD → gui.platform.wgnp.WGNPSteamAccRequestController.confirmEmail (Runtime class dictionary)
- gui.platform.wgnp.WGNPSteamAccRequestController — DECLARES_METHOD → gui.platform.wgnp.WGNPSteamAccRequestController.getEmailStatus (Runtime class dictionary)
- gui.platform.wgnp.WGNPSteamAccRequestController — DECLARES_PROPERTY → gui.platform.wgnp.WGNPSteamAccRequestController.emailAddedTime (Runtime property descriptor)
- gui.platform.wgnp.WGNPSteamAccRequestController — INHERITS → gui.platform.base.statuses.controller_mixin.StatusesMixin (Runtime class __bases__)
- gui.platform.wgnp.WGNPSteamAccRequestController — INHERITS → gui.platform.wgnp.base.controller.WGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.WGNPSteamAccRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController (Runtime class __bases__)
- gui.platform.wgnp — IMPORTS → gui.platform.wgnp.base (Runtime module namespace reference)
- gui.platform.wgnp — IMPORTS → gui.platform.wgnp.demo_account (Runtime module namespace reference)
- gui.platform.wgnp — IMPORTS → gui.platform.wgnp.general (Runtime module namespace reference)
- gui.platform.wgnp — IMPORTS → gui.platform.wgnp.steam_account (Runtime module namespace reference)
- gui.platform.wgnp — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:32Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 48 relationships.
