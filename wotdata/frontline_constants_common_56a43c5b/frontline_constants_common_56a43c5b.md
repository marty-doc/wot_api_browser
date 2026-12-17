# frontline.constants.common runtime API

- Module: frontline.constants.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:00Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### frontline.constants.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AmmunitionPanelConstants", 
    "EventBannerState", 
    "FRONTLINE_GROUPS", 
    "FrontlineConst", 
    "FrontlineState", 
    "GroupData", 
    "HIDDEN_PARAMS", 
    "PLUS_SIGN", 
    "RANDOM_GROUPS", 
    "SKILL_PARAM_SIGN", 
    "STATES_MAP", 
    "absolute_import"
  ]
}

### frontline.constants.common.AmmunitionPanelConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "NO_GROUP", 
    "OPTIONAL_DEVICES_AND_BOOSTERS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.constants.common.AmmunitionPanelConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.constants.common.AmmunitionPanelConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_constants.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.constants.common.EventBannerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.constants.common.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.constants.common.EventBannerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/constants/event_banner_state.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.constants.common.FrontlineConst

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BATTLE_ABILITIES", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.constants.common.FrontlineConst._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.constants.common.FrontlineConst", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/frontline_const.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.constants.common.FrontlineState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVE", 
    "ANNOUNCE", 
    "FINISHED", 
    "FROZEN", 
    "INTRO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### frontline.constants.common.GroupData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GroupData(groupID, sections)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "groupID", 
    "sections"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### frontline.constants.common.GroupData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.constants.common.GroupData", 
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

### frontline.constants.common.GroupData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GroupData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "frontline.constants.common.GroupData", 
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

### frontline.constants.common.GroupData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GroupData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "frontline.constants.common.GroupData", 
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

### frontline.constants.common.GroupData.groupID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.constants.common.GroupData"
}

### frontline.constants.common.GroupData.sections

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.constants.common.GroupData"
}

### frontline.constants.common.PLUS_SIGN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.constants.common.AmmunitionPanelConstants — DECLARES_METHOD → frontline.constants.common.AmmunitionPanelConstants._initialize (Runtime class dictionary)
- frontline.constants.common.AmmunitionPanelConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.constants.common.EventBannerState — DECLARES_METHOD → frontline.constants.common.EventBannerState._initialize (Runtime class dictionary)
- frontline.constants.common.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.constants.common.FrontlineConst — DECLARES_METHOD → frontline.constants.common.FrontlineConst._initialize (Runtime class dictionary)
- frontline.constants.common.FrontlineConst — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.constants.common.FrontlineState — INHERITS → enum.Enum (Runtime class __bases__)
- frontline.constants.common.GroupData — DECLARES_METHOD → frontline.constants.common.GroupData._asdict (Runtime class dictionary)
- frontline.constants.common.GroupData — DECLARES_METHOD → frontline.constants.common.GroupData._make (Runtime class dictionary)
- frontline.constants.common.GroupData — DECLARES_METHOD → frontline.constants.common.GroupData._replace (Runtime class dictionary)
- frontline.constants.common.GroupData — DECLARES_PROPERTY → frontline.constants.common.GroupData.groupID (Runtime property descriptor)
- frontline.constants.common.GroupData — DECLARES_PROPERTY → frontline.constants.common.GroupData.sections (Runtime property descriptor)
- frontline.constants.common.GroupData — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:00Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 13 relationships.
