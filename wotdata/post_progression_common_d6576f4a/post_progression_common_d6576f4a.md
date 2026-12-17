# post_progression_common runtime API

- Module: post_progression_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:26Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### post_progression_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
  "attribute_names": [
    "ACTION_TYPES", 
    "ALLOWED_ACTIONS_CATEGORIES", 
    "ALLOWED_CURRENCIES_FOR_BUY_MODIFICATION_STEP", 
    "ALLOWED_CURRENCIES_FOR_CUSTOM_ROLE_SLOT_CHANGE", 
    "ALLOWED_CURRENCIES_FOR_TREE_STEP", 
    "CUSTOM_ROLE_SLOT_CHANGE_PRICE", 
    "Callable", 
    "DEFAULT_LAYOUT_CAPACITY", 
    "Dict", 
    "EXT_DATA_PROGRESSION_KEY", 
    "EXT_DATA_SLOT_KEY", 
    "FEATURES_NAMES", 
    "FEATURE_BY_GROUP_ID", 
    "GROUP_ID_BY_FEATURE", 
    "GROUP_ID_BY_LAYOUT", 
    "ID_THRESHOLD", 
    "List", 
    "MAX_LAYOUTS_NUMBER_ON_VEHICLE", 
    "Optional", 
    "PAIR_TYPES", 
    "POST_PROGRESSION_ALL_PRICES", 
    "POST_PROGRESSION_BUY_MODIFICATIONS_PRICES", 
    "POST_PROGRESSION_DISABLED_SWITCHES_IDX", 
    "POST_PROGRESSION_FEATURES_IDX", 
    "POST_PROGRESSION_PAIRS_IDX", 
    "POST_PROGRESSION_UNLOCKS_IDX", 
    "POST_PROGRESSION_UNLOCK_AND_BUY_MODIFICATIONS_PRICES", 
    "POST_PROGRESSION_UNLOCK_MODIFICATIONS_PRICES", 
    "ROLESLOT_FEATURE", 
    "SERVER_SETTINGS_KEY", 
    "SETUPS_FEATURES", 
    "SWITCH_LAYOUT_CAPACITY", 
    "Set", 
    "TANK_SETUP_GROUPS", 
    "TYPE_CHECKING", 
    "TankSetupGroupsId", 
    "TankSetupLayouts", 
    "TankSetups", 
    "VEH_SKILL_TREE_ID_OFFSET", 
    "VehicleState", 
    "VehiclesPostProgression", 
    "absolute_import", 
    "chain", 
    "combinePackedCDs", 
    "copy", 
    "extractSelectedSetup", 
    "getLayoutCapacity", 
    "getSelectedVehicleAmmo", 
    "getSetupInAmmoFormatForEquipment", 
    "makeActionCompDescr", 
    "makeDefaultSetupsInVehicle", 
    "makeDefaultSetupsIndexes", 
    "packPostProgression", 
    "packVehSetupsIndexes", 
    "parseActionCompDescr", 
    "unpackActionCDs", 
    "unpackActiveModifications", 
    "unpackVehSetupsIndexes", 
    "viewitems"
  ]
}

### post_progression_common.ACTION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

### post_progression_common.CUSTOM_ROLE_SLOT_CHANGE_PRICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### post_progression_common.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### post_progression_common.DEFAULT_LAYOUT_CAPACITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### post_progression_common.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### post_progression_common.EXT_DATA_PROGRESSION_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### post_progression_common.EXT_DATA_SLOT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### post_progression_common.ID_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### post_progression_common.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### post_progression_common.PAIR_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FIRST", 
    "NOT_SET", 
    "SECOND"
  ], 
  "bases": []
}

### post_progression_common.POST_PROGRESSION_DISABLED_SWITCHES_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### post_progression_common.POST_PROGRESSION_FEATURES_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### post_progression_common.POST_PROGRESSION_PAIRS_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### post_progression_common.POST_PROGRESSION_UNLOCKS_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### post_progression_common.ROLESLOT_FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### post_progression_common.SERVER_SETTINGS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### post_progression_common.SWITCH_LAYOUT_CAPACITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### post_progression_common.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### post_progression_common.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### post_progression_common.TankSetupGroupsId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "OPTIONAL_DEVICES_AND_BOOSTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### post_progression_common.TankSetupLayouts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "EQUIPMENT", 
    "OPTIONAL_DEVICES", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### post_progression_common.TankSetups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "EQUIPMENT", 
    "OPTIONAL_DEVICES", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### post_progression_common.VEH_SKILL_TREE_ID_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### post_progression_common.VehicleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### post_progression_common.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState._VehicleState__getDefaultFeaturesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState._VehicleState__getDefaultPairsState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState._VehicleState__getDefaultUnlocksState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.addDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.addFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.addUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.clean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "removeUnlocks", 
      "removePairs", 
      "removeFeatures", 
      "removeDisabledSwitches"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.disabledSwitches

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "post_progression_common.VehicleState"
}

### post_progression_common.VehicleState.features

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "post_progression_common.VehicleState"
}

### post_progression_common.VehicleState.getDefaultState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.getPair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.hasFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.isResearchedTree

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.isSwitchDisabled

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.isUnlocked

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.pairs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "post_progression_common.VehicleState"
}

### post_progression_common.VehicleState.removeDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.removeFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.removePair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.removeUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.setPair

- Kind: method
- Signature: (self, stepID, pairTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stepID", 
      "pairTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.toActionCDs

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.toBattleActionCDsPack

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.toRawData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.toggleSwitchLayout

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehicleState.unlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "post_progression_common.VehicleState"
}

### post_progression_common.VehiclesPostProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ROOT_KEY", 
    "_VehiclesPostProgression__data", 
    "_VehiclesPostProgression__dataW", 
    "_storage", 
    "_storageW", 
    "clean", 
    "getDefaultStorage", 
    "getVehicleFeaturesList", 
    "getVehicleState", 
    "removeVehicleState", 
    "setVehicleState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### post_progression_common.VehiclesPostProgression._storage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "post_progression_common.VehiclesPostProgression"
}

### post_progression_common.VehiclesPostProgression._storageW

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "post_progression_common.VehiclesPostProgression"
}

### post_progression_common.VehiclesPostProgression.clean

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehiclesPostProgression", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehiclesPostProgression.getDefaultStorage

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehiclesPostProgression", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehiclesPostProgression.getVehicleFeaturesList

- Kind: method
- Signature: (self, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehiclesPostProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehiclesPostProgression.getVehicleState

- Kind: method
- Signature: (self, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehiclesPostProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehiclesPostProgression.removeVehicleState

- Kind: method
- Signature: (self, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehiclesPostProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.VehiclesPostProgression.setVehicleState

- Kind: method
- Signature: (self, vehTypeCD, vehicleState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "post_progression_common.VehiclesPostProgression", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeCD", 
      "vehicleState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### post_progression_common.combinePackedCDs

- Kind: function
- Signature: (actionCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.extractSelectedSetup

- Kind: function
- Signature: (setups, setupsIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "setups", 
      "setupsIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.getLayoutCapacity

- Kind: function
- Signature: (invData, layout, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "invData", 
      "layout", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.getSelectedVehicleAmmo

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.getSetupInAmmoFormatForEquipment

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.makeActionCompDescr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "actionType", 
      "itemId", 
      "subId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.makeDefaultSetupsInVehicle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.makeDefaultSetupsIndexes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.packPostProgression

- Kind: function
- Signature: (unlocks, pairs, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "unlocks", 
      "pairs", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.packVehSetupsIndexes

- Kind: function
- Signature: (vehSetupsIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehSetupsIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.parseActionCompDescr

- Kind: function
- Signature: (compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.unpackActionCDs

- Kind: function
- Signature: (actionCDs, vppCache, treeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "actionCDs", 
      "vppCache", 
      "treeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.unpackActiveModifications

- Kind: function
- Signature: (actionCDs, vppCache, treeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "actionCDs", 
      "vppCache", 
      "treeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.unpackVehSetupsIndexes

- Kind: function
- Signature: (vehSetupsIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehSetupsIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### post_progression_common.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- post_progression_common.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- post_progression_common.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- post_progression_common.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- post_progression_common.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- post_progression_common.List — INHERITS → __builtin__.list (Runtime class __bases__)
- post_progression_common.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- post_progression_common.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- post_progression_common.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- post_progression_common.TankSetupGroupsId — INHERITS → __builtin__.object (Runtime class __bases__)
- post_progression_common.TankSetupLayouts — INHERITS → __builtin__.object (Runtime class __bases__)
- post_progression_common.TankSetups — INHERITS → __builtin__.object (Runtime class __bases__)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.addDisabledSwitch (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.addFeature (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.addUnlock (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.clean (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.getDefaultState (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.getPair (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.hasFeature (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.isEmpty (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.isResearchedTree (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.isSwitchDisabled (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.isUnlocked (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.removeFeature (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.removePair (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.removeUnlock (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.setPair (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.toActionCDs (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.toRawData (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_METHOD → post_progression_common.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- post_progression_common.VehicleState — DECLARES_PROPERTY → post_progression_common.VehicleState.disabledSwitches (Runtime property descriptor)
- post_progression_common.VehicleState — DECLARES_PROPERTY → post_progression_common.VehicleState.features (Runtime property descriptor)
- post_progression_common.VehicleState — DECLARES_PROPERTY → post_progression_common.VehicleState.pairs (Runtime property descriptor)
- post_progression_common.VehicleState — DECLARES_PROPERTY → post_progression_common.VehicleState.unlocks (Runtime property descriptor)
- post_progression_common.VehicleState — INHERITS → __builtin__.object (Runtime class __bases__)
- post_progression_common.VehiclesPostProgression — DECLARES_METHOD → post_progression_common.VehiclesPostProgression.clean (Runtime class dictionary)
- post_progression_common.VehiclesPostProgression — DECLARES_METHOD → post_progression_common.VehiclesPostProgression.getDefaultStorage (Runtime class dictionary)
- post_progression_common.VehiclesPostProgression — DECLARES_METHOD → post_progression_common.VehiclesPostProgression.getVehicleFeaturesList (Runtime class dictionary)
- post_progression_common.VehiclesPostProgression — DECLARES_METHOD → post_progression_common.VehiclesPostProgression.getVehicleState (Runtime class dictionary)
- post_progression_common.VehiclesPostProgression — DECLARES_METHOD → post_progression_common.VehiclesPostProgression.removeVehicleState (Runtime class dictionary)
- post_progression_common.VehiclesPostProgression — DECLARES_METHOD → post_progression_common.VehiclesPostProgression.setVehicleState (Runtime class dictionary)
- post_progression_common.VehiclesPostProgression — DECLARES_PROPERTY → post_progression_common.VehiclesPostProgression._storage (Runtime property descriptor)
- post_progression_common.VehiclesPostProgression — DECLARES_PROPERTY → post_progression_common.VehiclesPostProgression._storageW (Runtime property descriptor)
- post_progression_common.VehiclesPostProgression — INHERITS → __builtin__.object (Runtime class __bases__)
- post_progression_common.chain — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:26Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 50 relationships.
