# fun_random.gui.shared.gui_items.vehicle runtime API

- Module: fun_random.gui.shared.gui_items.vehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:19Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### fun_random.gui.shared.gui_items.vehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ONLY_FUN_RANDOM_VEHICLE_CRITERIA", 
    "REQ_CRITERIA", 
    "VEHICLE_TAGS", 
    "absolute_import", 
    "checkForTags", 
    "isOnlyFunRandomVehicle", 
    "typing"
  ]
}

### fun_random.gui.shared.gui_items.vehicle.ONLY_FUN_RANDOM_VEHICLE_CRITERIA

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_protector", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_conditions", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
}

### fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.gui_items.vehicle.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.shared.gui_items.Vehicle.VEHICLE_TAGS", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.shared.gui_items.vehicle.checkForTags

- Kind: function
- Signature: (vTags, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vTags", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.gui_items.vehicle.isOnlyFunRandomVehicle

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/gui_items/vehicle.py", 
    "first_line": 14, 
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

- fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- fun_random.gui.shared.gui_items.vehicle.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.shared.gui_items.vehicle.VEHICLE_TAGS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.shared.gui_items.vehicle.VEHICLE_TAGS — INHERITS → gui.shared.gui_items.Vehicle.VEHICLE_TAGS (Runtime class __bases__)
- fun_random.gui.shared.gui_items.vehicle — EXPOSES_RUNTIME_INSTANCE → gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Instance found in module global namespace)
- fun_random.gui.shared.gui_items.vehicle — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:19Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
