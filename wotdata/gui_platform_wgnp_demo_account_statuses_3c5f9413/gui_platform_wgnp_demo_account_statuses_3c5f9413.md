# gui.platform.wgnp.demo_account.statuses runtime API

- Module: gui.platform.wgnp.demo_account.statuses
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:36Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.platform.wgnp.demo_account.statuses

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Codes", 
    "DemoAccCredentialsStatus", 
    "DemoAccNicknameStatus", 
    "EMAIL_CONFIRMATION_TOKEN_NAME", 
    "IItemsCache", 
    "Status", 
    "StatusTypes", 
    "createCredentialStatusFromResponse", 
    "createCredentialsConfirmationStatus", 
    "createNicknameStatusFromResponse", 
    "dependency", 
    "typing"
  ]
}

### gui.platform.wgnp.demo_account.statuses.Codes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus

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

### gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus.isSpaWeakPassword

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus"
}

### gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus.login

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus"
}

### gui.platform.wgnp.demo_account.statuses.DemoAccNicknameStatus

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

### gui.platform.wgnp.demo_account.statuses.DemoAccNicknameStatus.cost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.DemoAccNicknameStatus"
}

### gui.platform.wgnp.demo_account.statuses.EMAIL_CONFIRMATION_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.platform.wgnp.demo_account.statuses.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.platform.wgnp.demo_account.statuses.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.IItemsCache"
}

### gui.platform.wgnp.demo_account.statuses.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.statuses.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.statuses.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.statuses.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.statuses.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.IItemsCache"
}

### gui.platform.wgnp.demo_account.statuses.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.statuses.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.statuses.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.statuses.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.statuses.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.IItemsCache"
}

### gui.platform.wgnp.demo_account.statuses.Status

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_data", 
    "_type", 
    "data", 
    "isUndefined", 
    "type", 
    "typeIs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.wgnp.demo_account.statuses.Status.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.Status"
}

### gui.platform.wgnp.demo_account.statuses.Status.isUndefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.Status"
}

### gui.platform.wgnp.demo_account.statuses.Status.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.Status"
}

### gui.platform.wgnp.demo_account.statuses.Status.typeIs

- Kind: method
- Signature: (self, statusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.demo_account.statuses.Status", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "statusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/status.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.wgnp.demo_account.statuses.StatusTypes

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

### gui.platform.wgnp.demo_account.statuses.createCredentialStatusFromResponse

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

### gui.platform.wgnp.demo_account.statuses.createCredentialsConfirmationStatus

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

### gui.platform.wgnp.demo_account.statuses.createNicknameStatusFromResponse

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

- gui.platform.wgnp.demo_account.statuses.Codes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus.isSpaWeakPassword (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus.login (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus — INHERITS → gui.platform.base.statuses.status.Status (Runtime class __bases__)
- gui.platform.wgnp.demo_account.statuses.DemoAccNicknameStatus — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.statuses.DemoAccNicknameStatus.cost (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.DemoAccNicknameStatus — INHERITS → gui.platform.base.statuses.status.Status (Runtime class __bases__)
- gui.platform.wgnp.demo_account.statuses.IItemsCache — DECLARES_METHOD → gui.platform.wgnp.demo_account.statuses.IItemsCache.fini (Runtime class dictionary)
- gui.platform.wgnp.demo_account.statuses.IItemsCache — DECLARES_METHOD → gui.platform.wgnp.demo_account.statuses.IItemsCache.init (Runtime class dictionary)
- gui.platform.wgnp.demo_account.statuses.IItemsCache — DECLARES_METHOD → gui.platform.wgnp.demo_account.statuses.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.platform.wgnp.demo_account.statuses.IItemsCache — DECLARES_METHOD → gui.platform.wgnp.demo_account.statuses.IItemsCache.update (Runtime class dictionary)
- gui.platform.wgnp.demo_account.statuses.IItemsCache — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.statuses.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.IItemsCache — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.statuses.IItemsCache.items (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.IItemsCache — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.statuses.IItemsCache.waitForSync (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.platform.wgnp.demo_account.statuses.StatusTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.platform.wgnp.demo_account.statuses.Status — DECLARES_METHOD → gui.platform.wgnp.demo_account.statuses.Status.typeIs (Runtime class dictionary)
- gui.platform.wgnp.demo_account.statuses.Status — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.statuses.Status.data (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.Status — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.statuses.Status.isUndefined (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.Status — DECLARES_PROPERTY → gui.platform.wgnp.demo_account.statuses.Status.type (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.Status — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.wgnp.demo_account.statuses — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.platform.wgnp.demo_account.statuses — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:36Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 22 relationships.
