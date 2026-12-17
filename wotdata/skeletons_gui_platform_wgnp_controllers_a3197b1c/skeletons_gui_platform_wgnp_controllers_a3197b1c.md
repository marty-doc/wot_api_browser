# skeletons.gui.platform.wgnp_controllers runtime API

- Module: skeletons.gui.platform.wgnp_controllers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:29Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### skeletons.gui.platform.wgnp_controllers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT_CONTEXT", 
    "IPlatformRequestController", 
    "IWGNPDemoAccRequestController", 
    "IWGNPGeneralRequestController", 
    "IWGNPRequestController", 
    "IWGNPSteamAccRequestController", 
    "absolute_import", 
    "typing", 
    "wg_async"
  ]
}

### skeletons.gui.platform.wgnp_controllers.DEFAULT_CONTEXT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### skeletons.gui.platform.wgnp_controllers.IPlatformRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.platform.wgnp_controllers.IPlatformRequestController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IPlatformRequestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/controller.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.platform.wgnp_controllers.IPlatformRequestController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IPlatformRequestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/controller.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController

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

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.addCredentials

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController", 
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

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.changeNickname

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController", 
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

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.confirmCredentials

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController", 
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

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.credentialsAddedTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController"
}

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.getCredentialsStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController", 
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

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.getCurrentStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController", 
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

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.getNicknameStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController", 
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

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.statusEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController"
}

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.validateNickname

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController", 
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

### skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController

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

### skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController.getAccountCountry

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController", 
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

### skeletons.gui.platform.wgnp_controllers.IWGNPRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "settings"
  ], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

### skeletons.gui.platform.wgnp_controllers.IWGNPRequestController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
}

### skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController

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

### skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.addEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController", 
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

### skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.confirmEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController", 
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

### skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.emailAddedTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController"
}

### skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.getEmailStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController", 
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

### skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.statusEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.platform.wgnp_controllers.IPlatformRequestController — DECLARES_METHOD → skeletons.gui.platform.wgnp_controllers.IPlatformRequestController.fini (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IPlatformRequestController — DECLARES_METHOD → skeletons.gui.platform.wgnp_controllers.IPlatformRequestController.init (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IPlatformRequestController — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController — DECLARES_METHOD → skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.addCredentials (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController — DECLARES_METHOD → skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.changeNickname (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController — DECLARES_METHOD → skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.confirmCredentials (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController — DECLARES_METHOD → skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.getCredentialsStatus (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController — DECLARES_METHOD → skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.getCurrentStatus (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController — DECLARES_METHOD → skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.getNicknameStatus (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController — DECLARES_METHOD → skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.validateNickname (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController — DECLARES_PROPERTY → skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.credentialsAddedTime (Runtime property descriptor)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController — DECLARES_PROPERTY → skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.statusEvents (Runtime property descriptor)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController — DECLARES_METHOD → skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController.getAccountCountry (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- skeletons.gui.platform.wgnp_controllers.IWGNPRequestController — DECLARES_PROPERTY → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController.settings (Runtime property descriptor)
- skeletons.gui.platform.wgnp_controllers.IWGNPRequestController — INHERITS → skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController — DECLARES_METHOD → skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.addEmail (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController — DECLARES_METHOD → skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.confirmEmail (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController — DECLARES_METHOD → skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.getEmailStatus (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController — DECLARES_PROPERTY → skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.emailAddedTime (Runtime property descriptor)
- skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController — DECLARES_PROPERTY → skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.statusEvents (Runtime property descriptor)
- skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- skeletons.gui.platform.wgnp_controllers — IMPORTS → typing (Runtime module namespace reference)
- skeletons.gui.platform.wgnp_controllers — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:29Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 25 relationships.
