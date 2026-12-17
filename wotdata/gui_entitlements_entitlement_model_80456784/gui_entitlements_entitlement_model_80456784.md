# gui.entitlements.entitlement_model runtime API

- Module: gui.entitlements.entitlement_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:04Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.entitlements.entitlement_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AgateEntitlement", 
    "AgateEntitlementsModel", 
    "time_utils"
  ]
}

### gui.entitlements.entitlement_model.AgateEntitlement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_AgateEntitlement__amount", 
    "_AgateEntitlement__expiresAt", 
    "_AgateEntitlement__isOnHold", 
    "_AgateEntitlement__name", 
    "createFromResponseData", 
    "getAmount", 
    "getExpiresAtData", 
    "getExpiresAtInTimestamp", 
    "getName", 
    "isExpires", 
    "isOnHold"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.entitlements.entitlement_model.AgateEntitlement.createFromResponseData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlement", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "data", 
      "onHold"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlement.getAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlement.getExpiresAtData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlement.getExpiresAtInTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlement.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlement.isExpires

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlement.isOnHold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_AgateEntitlementsModel__balance", 
    "_AgateEntitlementsModel__getDictFromResponseList", 
    "_AgateEntitlementsModel__onHoldConsumed", 
    "_AgateEntitlementsModel__onHoldGranted", 
    "_AgateEntitlementsModel__parseResponseData", 
    "_AgateEntitlementsModel__updateData", 
    "clear", 
    "getBalanceEntitlement", 
    "getBalanceEntitlements", 
    "getHoldConsumedEntitlement", 
    "getHoldConsumedEntitlements", 
    "getHoldGrantedEntitlement", 
    "getHoldGrantedEntitlements", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel._AgateEntitlementsModel__getDictFromResponseList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "responseList", 
      "onHold"
    ], 
    "code_flags": 3, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel._AgateEntitlementsModel__parseResponseData

- Kind: method
- Signature: (self, responseData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "responseData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel._AgateEntitlementsModel__updateData

- Kind: method
- Signature: (self, old, new, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "old", 
      "new", 
      "code"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel.getBalanceEntitlement

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel.getBalanceEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel.getHoldConsumedEntitlement

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel.getHoldConsumedEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel.getHoldGrantedEntitlement

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel.getHoldGrantedEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel.update

- Kind: method
- Signature: (self, requestCodes, responseData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestCodes", 
      "responseData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_model.py", 
    "first_line": 71, 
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

- gui.entitlements.entitlement_model.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlementsModel._AgateEntitlementsModel__getDictFromResponseList (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlementsModel._AgateEntitlementsModel__parseResponseData (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlementsModel._AgateEntitlementsModel__updateData (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlementsModel.clear (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlementsModel.getBalanceEntitlement (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlementsModel.getBalanceEntitlements (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlementsModel.getHoldConsumedEntitlement (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlementsModel.getHoldConsumedEntitlements (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlementsModel.getHoldGrantedEntitlement (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlementsModel.getHoldGrantedEntitlements (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlementsModel.update (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlementsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.entitlements.entitlement_model.AgateEntitlement — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlement.createFromResponseData (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlement — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlement.getAmount (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlement — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlement.getExpiresAtData (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlement — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlement.getExpiresAtInTimestamp (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlement — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlement.getName (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlement — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlement.isExpires (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlement — DECLARES_METHOD → gui.entitlements.entitlement_model.AgateEntitlement.isOnHold (Runtime class dictionary)
- gui.entitlements.entitlement_model.AgateEntitlement — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.entitlements.entitlement_model — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:04Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 21 relationships.
