# gui.entitlements.entitlement_model runtime API

- Module: gui.entitlements.entitlement_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:54Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.entitlements.entitlement_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 16, 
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
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlement"
}

### gui.entitlements.entitlement_model.AgateEntitlement.getAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlement"
}

### gui.entitlements.entitlement_model.AgateEntitlement.getExpiresAtData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlement"
}

### gui.entitlements.entitlement_model.AgateEntitlement.getExpiresAtInTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlement"
}

### gui.entitlements.entitlement_model.AgateEntitlement.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlement"
}

### gui.entitlements.entitlement_model.AgateEntitlement.isExpires

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlement"
}

### gui.entitlements.entitlement_model.AgateEntitlement.isOnHold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlement"
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel"
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel._AgateEntitlementsModel__parseResponseData

- Kind: method
- Signature: (self, responseData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel"
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel._AgateEntitlementsModel__updateData

- Kind: method
- Signature: (self, old, new, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel"
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel"
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel.getBalanceEntitlement

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel"
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel.getBalanceEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel"
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel.getHoldConsumedEntitlement

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel"
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel.getHoldConsumedEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel"
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel.getHoldGrantedEntitlement

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel"
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel.getHoldGrantedEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel"
}

### gui.entitlements.entitlement_model.AgateEntitlementsModel.update

- Kind: method
- Signature: (self, requestCodes, responseData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlement_model.AgateEntitlementsModel"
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

- 2026-12-12T22:45:23Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 21 relationships.
