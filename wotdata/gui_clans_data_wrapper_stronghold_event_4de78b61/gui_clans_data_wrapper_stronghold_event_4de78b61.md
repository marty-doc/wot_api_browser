# gui.clans.data_wrapper.stronghold_event runtime API

- Module: gui.clans.data_wrapper.stronghold_event
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:44Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### gui.clans.data_wrapper.stronghold_event

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FieldsCheckerMixin", 
    "StrongholdEventClanInfoData", 
    "StrongholdEventConfig", 
    "StrongholdEventSettingsData", 
    "_StrongholdEventClanInfoData", 
    "_StrongholdEventConfig", 
    "_StrongholdEventSettingsData", 
    "fmtUnavailableValue", 
    "makeTupleByDict", 
    "namedtuple"
  ]
}

### gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getCriticalFields", 
    "isFieldValid", 
    "isValid", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin._getCriticalFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin.isFieldValid

- Kind: method
- Signature: (self, fieldName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fieldName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getPrimeTimeEnd", 
    "getPrimeTimeStart"
  ], 
  "bases": [
    "gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData.getPrimeTimeEnd

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData.getPrimeTimeStart

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getEndDate", 
    "getStartDate", 
    "getUnfreezeVehicleRoles", 
    "getVisibleEndDate", 
    "getVisibleStartDate"
  ], 
  "bases": [
    "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getEndDate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getStartDate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getUnfreezeVehicleRoles

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getVisibleEndDate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getVisibleStartDate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getEndDate", 
    "getEventConfig", 
    "getStartDate"
  ], 
  "bases": [
    "gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/stronghold_event.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData.getEventConfig

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/stronghold_event.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_StrongholdEventClanInfoData(primetime_start, primetime_end)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "primetime_end", 
    "primetime_start"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _StrongholdEventClanInfoData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _StrongholdEventClanInfoData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData.primetime_end

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData"
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData.primetime_start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData"
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_StrongholdEventConfig(name, vehicle_levels, primetimes, set_primetimes_roles, reset_authority_role, min_destroy_vehicle_for_victory, min_destroy_vehicle_for_defeat, visible_start_date, event_start_date, visible_end_date, event_end_date, show_top_medal, unfreeze_vehicle_roles)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "event_end_date", 
    "event_start_date", 
    "min_destroy_vehicle_for_defeat", 
    "min_destroy_vehicle_for_victory", 
    "name", 
    "primetimes", 
    "reset_authority_role", 
    "set_primetimes_roles", 
    "show_top_medal", 
    "unfreeze_vehicle_roles", 
    "vehicle_levels", 
    "visible_end_date", 
    "visible_start_date"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _StrongholdEventConfig object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _StrongholdEventConfig object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.event_end_date

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.event_start_date

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.min_destroy_vehicle_for_defeat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.min_destroy_vehicle_for_victory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.primetimes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.reset_authority_role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.set_primetimes_roles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.show_top_medal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.unfreeze_vehicle_roles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 12

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.vehicle_levels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.visible_end_date

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.visible_start_date

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_StrongholdEventClanInfoData(event_config,)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "event_config"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _StrongholdEventClanInfoData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _StrongholdEventClanInfoData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData.event_config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData"
}

### gui.clans.data_wrapper.stronghold_event.fmtUnavailableValue

- Kind: function
- Signature: (fields=(), dummy=--)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "fields", 
      "dummy"
    ], 
    "code_flags": 3, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "--"
    ], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.stronghold_event.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ntClass", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.stronghold_event.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin._getCriticalFields (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin.isFieldValid (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin.isValid (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin.update (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData.getPrimeTimeEnd (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData.getPrimeTimeStart (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData — INHERITS → gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getEndDate (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getStartDate (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getUnfreezeVehicleRoles (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getVisibleEndDate (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getVisibleStartDate (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig — INHERITS → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData.getEndDate (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData.getEventConfig (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData.getStartDate (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData — INHERITS → gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData._make (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData._replace (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData — DECLARES_PROPERTY → gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData.primetime_end (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData — DECLARES_PROPERTY → gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData.primetime_start (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig._make (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig._replace (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — DECLARES_PROPERTY → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.event_end_date (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — DECLARES_PROPERTY → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.event_start_date (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — DECLARES_PROPERTY → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.min_destroy_vehicle_for_defeat (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — DECLARES_PROPERTY → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.min_destroy_vehicle_for_victory (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — DECLARES_PROPERTY → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.name (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — DECLARES_PROPERTY → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.primetimes (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — DECLARES_PROPERTY → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.reset_authority_role (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — DECLARES_PROPERTY → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.set_primetimes_roles (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — DECLARES_PROPERTY → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.show_top_medal (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — DECLARES_PROPERTY → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.unfreeze_vehicle_roles (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — DECLARES_PROPERTY → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.vehicle_levels (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — DECLARES_PROPERTY → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.visible_end_date (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — DECLARES_PROPERTY → gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.visible_start_date (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData._make (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData — DECLARES_METHOD → gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData._replace (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData — DECLARES_PROPERTY → gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData.event_config (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:44Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 49 relationships.
