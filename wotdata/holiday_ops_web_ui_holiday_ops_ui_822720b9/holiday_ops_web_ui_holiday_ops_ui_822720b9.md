# holiday_ops.web.ui.holiday_ops_ui runtime API

- Module: holiday_ops.web.ui.holiday_ops_ui
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:54Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### holiday_ops.web.ui.holiday_ops_ui

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Field", 
    "HO_TOOLTIPS", 
    "HolidayOpsUtilWebApi", 
    "HolidayOpsUtilWebMixin", 
    "UtilWebApi", 
    "W2CSchema", 
    "_ShowResourceTooltipSchema", 
    "absolute_import", 
    "w2c", 
    "w2capi"
  ]
}

### holiday_ops.web.ui.holiday_ops_ui.Field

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

### holiday_ops.web.ui.holiday_ops_ui.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.Field", 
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

### holiday_ops.web.ui.holiday_ops_ui.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.Field", 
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

### holiday_ops.web.ui.holiday_ops_ui.HO_TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "COLLAPSE_CUSTOMIZATION_ITEM_AWARD", 
    "HO_COIN_TOKEN", 
    "HO_COMMON_SET", 
    "HO_RANDOM_RESOURCE", 
    "HO_RESOURCE", 
    "HO_RESOURCE_FOR_SHOP", 
    "HO_RESOURCE_LIST", 
    "HO_REWARD_KIT_RESTRICTION", 
    "HO_SACK_RANDOM_REWARD", 
    "HO_TANKMAN_NOT_RECRUITED", 
    "SHORT_COLLAPSE_CUSTOMIZATION_ITEM_AWARD", 
    "TANKMAN_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin"
  ]
}

### holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "showRandomResourceTooltip", 
    "showResourceListTooltip", 
    "showResourceTooltip", 
    "showRestrictionTooltip"
  ], 
  "bases": [
    "web.web_client_api.ui.UtilWebApi"
  ]
}

### holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin.showRandomResourceTooltip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin", 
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

### holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin.showResourceListTooltip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin", 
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

### holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin.showResourceTooltip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin", 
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

### holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin.showRestrictionTooltip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin", 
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

### holiday_ops.web.ui.holiday_ops_ui.UtilWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_utilFini", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.util.UtilWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin", 
    "web.web_client_api.ui.waiting.WaitingWebApiMixin"
  ]
}

### holiday_ops.web.ui.holiday_ops_ui.UtilWebApi._utilFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.UtilWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ui/__init__.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.web.ui.holiday_ops_ui.UtilWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.UtilWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.web.ui.holiday_ops_ui.W2CSchema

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

### holiday_ops.web.ui.holiday_ops_ui._ShowResourceTooltipSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "args", 
    "x", 
    "y"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### holiday_ops.web.ui.holiday_ops_ui.w2c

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

### holiday_ops.web.ui.holiday_ops_ui.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "key", 
      "finiHandlerName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 383, 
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

- holiday_ops.web.ui.holiday_ops_ui.Field — DECLARES_METHOD → holiday_ops.web.ui.holiday_ops_ui.Field.hasType (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.Field — DECLARES_METHOD → holiday_ops.web.ui.holiday_ops_ui.Field.hasValidator (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui.HO_TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebApi — DECLARES_METHOD → holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebApi.getHandlers (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebApi — INHERITS → holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin — DECLARES_METHOD → holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin.showRandomResourceTooltip (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin — DECLARES_METHOD → holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin.showResourceListTooltip (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin — DECLARES_METHOD → holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin.showResourceTooltip (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin — DECLARES_METHOD → holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin.showRestrictionTooltip (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin — INHERITS → web.web_client_api.ui.UtilWebApi (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui.UtilWebApi — DECLARES_METHOD → holiday_ops.web.ui.holiday_ops_ui.UtilWebApi._utilFini (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.UtilWebApi — DECLARES_METHOD → holiday_ops.web.ui.holiday_ops_ui.UtilWebApi.getHandlers (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.UtilWebApi — INHERITS → web.web_client_api.ui.util.UtilWebApiMixin (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui.UtilWebApi — INHERITS → web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui.UtilWebApi — INHERITS → web.web_client_api.ui.waiting.WaitingWebApiMixin (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui._ShowResourceTooltipSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:54Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 18 relationships.
