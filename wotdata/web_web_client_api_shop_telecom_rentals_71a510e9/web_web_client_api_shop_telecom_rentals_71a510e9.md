# web.web_client_api.shop.telecom_rentals runtime API

- Module: web.web_client_api.shop.telecom_rentals
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:41Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### web.web_client_api.shop.telecom_rentals

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "Field", 
    "R", 
    "SystemMessages", 
    "TelecomRentals", 
    "TelecomRentalsWebApiMixin", 
    "W2CSchema", 
    "_TelecomRentalsRentVehicleInfoSchema", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "getUserName", 
    "getVehicleType", 
    "logging", 
    "w2c"
  ]
}

### web.web_client_api.shop.telecom_rentals.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.telecom_rentals.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_lobbyContext", 
    "_onCmdResponseReceived", 
    "getAvailableRentCount", 
    "getRentsPending", 
    "getRosterExpirationTime", 
    "getTotalRentCount", 
    "hasPartnership", 
    "isActive", 
    "isBlocked", 
    "itemsCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetRentsPending", 
    "setAccount", 
    "setRentPending", 
    "setRentalTokensDev", 
    "simulateRentTank", 
    "synchronize", 
    "togglePartnership"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals._onCmdResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "resultID", 
      "requestID", 
      "errorStr", 
      "errorMsg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals.getAvailableRentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals.getRentsPending

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals.getRosterExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals.getTotalRentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals.hasPartnership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals.isBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals.resetRentsPending

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals.setRentPending

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals.setRentalTokensDev

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals.simulateRentTank

- Kind: method
- Signature: (self, tankId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentals.togglePartnership

- Kind: method
- Signature: (self, partnershipState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentals", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partnershipState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTelecomRentalsInfo", 
    "telecomRentDelayed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin.getTelecomRentalsInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin.telecomRentDelayed

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.telecom_rentals.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.shop.telecom_rentals._TelecomRentalsRentVehicleInfoSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "vehCD"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.shop.telecom_rentals._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### web.web_client_api.shop.telecom_rentals.getUserName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "textPrefix"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.getVehicleType

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.telecom_rentals.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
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

- web.web_client_api.shop.telecom_rentals.Field — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.Field.hasType (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.Field — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin.getTelecomRentalsInfo (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin.telecomRentDelayed (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals._onCmdResponseReceived (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals.getAvailableRentCount (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals.getRentsPending (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals.getRosterExpirationTime (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals.getTotalRentCount (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals.hasPartnership (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals.isActive (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals.isBlocked (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals.onAccountBecomeNonPlayer (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals.onAccountBecomePlayer (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals.resetRentsPending (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals.setAccount (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals.setRentPending (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals.setRentalTokensDev (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals.simulateRentTank (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals.synchronize (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — DECLARES_METHOD → web.web_client_api.shop.telecom_rentals.TelecomRentals.togglePartnership (Runtime class dictionary)
- web.web_client_api.shop.telecom_rentals.TelecomRentals — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.telecom_rentals.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.shop.telecom_rentals._TelecomRentalsRentVehicleInfoSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.telecom_rentals — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- web.web_client_api.shop.telecom_rentals — IMPORTS → BigWorld (Runtime module namespace reference)
- web.web_client_api.shop.telecom_rentals — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- web.web_client_api.shop.telecom_rentals — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- web.web_client_api.shop.telecom_rentals — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:41Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 31 relationships.
