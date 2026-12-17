# items.components.post_progression_components runtime API

- Module: items.components.post_progression_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:08Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### items.components.post_progression_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "ACTION_TYPES", 
    "ALLOWED_ACTIONS_CATEGORIES", 
    "ALLOWED_CURRENCIES_FOR_BUY_MODIFICATION_STEP", 
    "ALLOWED_CURRENCIES_FOR_TREE_STEP", 
    "ActionItem", 
    "Dict", 
    "FEATURES_NAMES", 
    "ID_THRESHOLD", 
    "IS_CLIENT", 
    "IS_WEB", 
    "List", 
    "Modification", 
    "Optional", 
    "PAIR_TYPES", 
    "POST_PROGRESSION_BUY_MODIFICATIONS_PRICES", 
    "POST_PROGRESSION_UNLOCK_AND_BUY_MODIFICATIONS_PRICES", 
    "POST_PROGRESSION_UNLOCK_MODIFICATIONS_PRICES", 
    "PairModification", 
    "PostProgressionCache", 
    "ProgressionFeature", 
    "ProgressionTree", 
    "ResMgr", 
    "Set", 
    "SimpleItem", 
    "SoftException", 
    "TTC_TOOLTIP_SECTIONS", 
    "TreeStep", 
    "Tuple", 
    "Union", 
    "VehicleFilter", 
    "_XML_NAMESPACE", 
    "_xml", 
    "absolute_import", 
    "constants", 
    "getActiveModifications", 
    "getFeatures", 
    "listvalues", 
    "parseActionCompDescr", 
    "readKpi", 
    "readModifiers", 
    "unpackActiveModifications", 
    "viewitems"
  ]
}

### items.components.post_progression_components.ACTION_TYPES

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

### items.components.post_progression_components.ActionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_readCategories", 
    "actionType", 
    "categories", 
    "imgName", 
    "locName", 
    "name", 
    "readFromXML", 
    "tooltipSection"
  ], 
  "bases": [
    "items.components.post_progression_components.SimpleItem"
  ]
}

### items.components.post_progression_components.ActionItem._readCategories

- Kind: method
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.ActionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.ActionItem.readFromXML

- Kind: method
- Signature: (self, xmlCtx, section, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.ActionItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.components.post_progression_components.Dict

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

### items.components.post_progression_components.ID_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.post_progression_components.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.post_progression_components.IS_WEB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.post_progression_components.List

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

### items.components.post_progression_components.Modification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "kpi", 
    "modifiers", 
    "readFromXML"
  ], 
  "bases": [
    "items.components.post_progression_components.ActionItem"
  ]
}

### items.components.post_progression_components.Modification.readFromXML

- Kind: method
- Signature: (self, xmlCtx, section, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.Modification", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.components.post_progression_components.PAIR_TYPES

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

### items.components.post_progression_components.PairModification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_readModificationID", 
    "first", 
    "readFromXML", 
    "second"
  ], 
  "bases": [
    "items.components.post_progression_components.ActionItem"
  ]
}

### items.components.post_progression_components.PairModification._readModificationID

- Kind: method
- Signature: (xmlCtx, section, modificationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.PairModification", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "modificationIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.PairModification.readFromXML

- Kind: method
- Signature: (self, xmlCtx, section, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.PairModification", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.components.post_progression_components.PostProgressionCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_featureIDs", 
    "_features", 
    "_modificationIDs", 
    "_modifications", 
    "_pairIDs", 
    "_pairs", 
    "_prices", 
    "_readItems", 
    "_readPrices", 
    "_treeIDs", 
    "_trees", 
    "actionToStorage", 
    "featureIDs", 
    "features", 
    "getAction", 
    "getChildActions", 
    "getModificationByName", 
    "modificationIDs", 
    "modifications", 
    "pairIDs", 
    "pairs", 
    "prices", 
    "treeIDs", 
    "trees"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.post_progression_components.PostProgressionCache._readItems

- Kind: method
- Signature: (self, xmlPath, classObj, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.PostProgressionCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlPath", 
      "classObj"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.components.post_progression_components.PostProgressionCache._readPrices

- Kind: method
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.PostProgressionCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.PostProgressionCache.featureIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.post_progression_components.PostProgressionCache"
}

### items.components.post_progression_components.PostProgressionCache.features

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.post_progression_components.PostProgressionCache"
}

### items.components.post_progression_components.PostProgressionCache.getAction

- Kind: method
- Signature: (self, actionType, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.PostProgressionCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionType", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.PostProgressionCache.getChildActions

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.PostProgressionCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.PostProgressionCache.getModificationByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.PostProgressionCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.PostProgressionCache.modificationIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.post_progression_components.PostProgressionCache"
}

### items.components.post_progression_components.PostProgressionCache.modifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.post_progression_components.PostProgressionCache"
}

### items.components.post_progression_components.PostProgressionCache.pairIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.post_progression_components.PostProgressionCache"
}

### items.components.post_progression_components.PostProgressionCache.pairs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.post_progression_components.PostProgressionCache"
}

### items.components.post_progression_components.PostProgressionCache.prices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.post_progression_components.PostProgressionCache"
}

### items.components.post_progression_components.PostProgressionCache.treeIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.post_progression_components.PostProgressionCache"
}

### items.components.post_progression_components.PostProgressionCache.trees

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.post_progression_components.PostProgressionCache"
}

### items.components.post_progression_components.ProgressionFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "readFromXML"
  ], 
  "bases": [
    "items.components.post_progression_components.ActionItem"
  ]
}

### items.components.post_progression_components.ProgressionFeature.readFromXML

- Kind: method
- Signature: (self, xmlCtx, section, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.ProgressionFeature", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.components.post_progression_components.ProgressionTree

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_validateLevels", 
    "ppBattleIndex", 
    "readFromXML", 
    "rootStep", 
    "steps"
  ], 
  "bases": [
    "items.components.post_progression_components.SimpleItem"
  ]
}

### items.components.post_progression_components.ProgressionTree._validateLevels

- Kind: method
- Signature: (self, xmlCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.ProgressionTree", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xmlCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.ProgressionTree.readFromXML

- Kind: method
- Signature: (self, xmlCtx, section, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.ProgressionTree", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.components.post_progression_components.Set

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

### items.components.post_progression_components.SimpleItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "id", 
    "readFromXML"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.post_progression_components.SimpleItem.readFromXML

- Kind: method
- Signature: (self, xmlCtx, section, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.SimpleItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.components.post_progression_components.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### items.components.post_progression_components.TTC_TOOLTIP_SECTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CREW_MASTERY", 
    "EQUIPMENT", 
    "SKILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.post_progression_components.TreeStep

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_readAction", 
    "action", 
    "addRequiredUnlock", 
    "directions", 
    "level", 
    "position", 
    "priceTag", 
    "readFromXML", 
    "requiredUnlocks", 
    "type", 
    "unlockStrategy", 
    "unlocks", 
    "vehicleFilter"
  ], 
  "bases": [
    "items.components.post_progression_components.SimpleItem"
  ]
}

### items.components.post_progression_components.TreeStep._readAction

- Kind: method
- Signature: (xmlCtx, section, actionResolvers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.TreeStep", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "actionResolvers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.TreeStep.addRequiredUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.TreeStep", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.TreeStep.readFromXML

- Kind: method
- Signature: (self, xmlCtx, section, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.TreeStep", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.components.post_progression_components.Tuple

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
    "__builtin__.tuple"
  ]
}

### items.components.post_progression_components.VehicleFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_checkCompatibility", 
    "_getSubFilters", 
    "_getSubFiltersForVehType", 
    "_readVehicleFilterInfo", 
    "checkCompatibility", 
    "checkCompatibilityWithComponents", 
    "checkCompatibilityWithVehType", 
    "compatibleNations", 
    "getLevelRange", 
    "readVehicleFilter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.post_progression_components.VehicleFilter._checkCompatibility

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.VehicleFilter._getSubFilters

- Kind: method
- Signature: (filters, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filters", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.VehicleFilter._getSubFiltersForVehType

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.VehicleFilter._readVehicleFilterInfo

- Kind: method
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.VehicleFilter.checkCompatibility

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.VehicleFilter.checkCompatibilityWithComponents

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.VehicleFilter.checkCompatibilityWithVehType

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.VehicleFilter.compatibleNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.VehicleFilter.getLevelRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.VehicleFilter.readVehicleFilter

- Kind: method
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components._XML_NAMESPACE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.components.post_progression_components.getActiveModifications

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "actionCDs", 
      "vppCache", 
      "postProgressionTree"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.getFeatures

- Kind: function
- Signature: (actionCDs, vppCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionCDs", 
      "vppCache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.parseActionCompDescr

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

### items.components.post_progression_components.readKpi

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.readModifiers

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/attributes_helpers.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.post_progression_components.unpackActiveModifications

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

### items.components.post_progression_components.viewitems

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

- items.components.post_progression_components.ActionItem — DECLARES_METHOD → items.components.post_progression_components.ActionItem._readCategories (Runtime class dictionary)
- items.components.post_progression_components.ActionItem — DECLARES_METHOD → items.components.post_progression_components.ActionItem.readFromXML (Runtime class dictionary)
- items.components.post_progression_components.ActionItem — INHERITS → items.components.post_progression_components.SimpleItem (Runtime class __bases__)
- items.components.post_progression_components.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.components.post_progression_components.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.components.post_progression_components.List — INHERITS → __builtin__.list (Runtime class __bases__)
- items.components.post_progression_components.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- items.components.post_progression_components.Modification — DECLARES_METHOD → items.components.post_progression_components.Modification.readFromXML (Runtime class dictionary)
- items.components.post_progression_components.Modification — INHERITS → items.components.post_progression_components.ActionItem (Runtime class __bases__)
- items.components.post_progression_components.PairModification — DECLARES_METHOD → items.components.post_progression_components.PairModification._readModificationID (Runtime class dictionary)
- items.components.post_progression_components.PairModification — DECLARES_METHOD → items.components.post_progression_components.PairModification.readFromXML (Runtime class dictionary)
- items.components.post_progression_components.PairModification — INHERITS → items.components.post_progression_components.ActionItem (Runtime class __bases__)
- items.components.post_progression_components.PostProgressionCache — DECLARES_METHOD → items.components.post_progression_components.PostProgressionCache._readItems (Runtime class dictionary)
- items.components.post_progression_components.PostProgressionCache — DECLARES_METHOD → items.components.post_progression_components.PostProgressionCache._readPrices (Runtime class dictionary)
- items.components.post_progression_components.PostProgressionCache — DECLARES_METHOD → items.components.post_progression_components.PostProgressionCache.getAction (Runtime class dictionary)
- items.components.post_progression_components.PostProgressionCache — DECLARES_METHOD → items.components.post_progression_components.PostProgressionCache.getChildActions (Runtime class dictionary)
- items.components.post_progression_components.PostProgressionCache — DECLARES_METHOD → items.components.post_progression_components.PostProgressionCache.getModificationByName (Runtime class dictionary)
- items.components.post_progression_components.PostProgressionCache — DECLARES_PROPERTY → items.components.post_progression_components.PostProgressionCache.featureIDs (Runtime property descriptor)
- items.components.post_progression_components.PostProgressionCache — DECLARES_PROPERTY → items.components.post_progression_components.PostProgressionCache.features (Runtime property descriptor)
- items.components.post_progression_components.PostProgressionCache — DECLARES_PROPERTY → items.components.post_progression_components.PostProgressionCache.modificationIDs (Runtime property descriptor)
- items.components.post_progression_components.PostProgressionCache — DECLARES_PROPERTY → items.components.post_progression_components.PostProgressionCache.modifications (Runtime property descriptor)
- items.components.post_progression_components.PostProgressionCache — DECLARES_PROPERTY → items.components.post_progression_components.PostProgressionCache.pairIDs (Runtime property descriptor)
- items.components.post_progression_components.PostProgressionCache — DECLARES_PROPERTY → items.components.post_progression_components.PostProgressionCache.pairs (Runtime property descriptor)
- items.components.post_progression_components.PostProgressionCache — DECLARES_PROPERTY → items.components.post_progression_components.PostProgressionCache.prices (Runtime property descriptor)
- items.components.post_progression_components.PostProgressionCache — DECLARES_PROPERTY → items.components.post_progression_components.PostProgressionCache.treeIDs (Runtime property descriptor)
- items.components.post_progression_components.PostProgressionCache — DECLARES_PROPERTY → items.components.post_progression_components.PostProgressionCache.trees (Runtime property descriptor)
- items.components.post_progression_components.PostProgressionCache — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.post_progression_components.ProgressionFeature — DECLARES_METHOD → items.components.post_progression_components.ProgressionFeature.readFromXML (Runtime class dictionary)
- items.components.post_progression_components.ProgressionFeature — INHERITS → items.components.post_progression_components.ActionItem (Runtime class __bases__)
- items.components.post_progression_components.ProgressionTree — DECLARES_METHOD → items.components.post_progression_components.ProgressionTree._validateLevels (Runtime class dictionary)
- items.components.post_progression_components.ProgressionTree — DECLARES_METHOD → items.components.post_progression_components.ProgressionTree.readFromXML (Runtime class dictionary)
- items.components.post_progression_components.ProgressionTree — INHERITS → items.components.post_progression_components.SimpleItem (Runtime class __bases__)
- items.components.post_progression_components.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- items.components.post_progression_components.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- items.components.post_progression_components.SimpleItem — DECLARES_METHOD → items.components.post_progression_components.SimpleItem.readFromXML (Runtime class dictionary)
- items.components.post_progression_components.SimpleItem — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.post_progression_components.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.components.post_progression_components.TTC_TOOLTIP_SECTIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.post_progression_components.TreeStep — DECLARES_METHOD → items.components.post_progression_components.TreeStep._readAction (Runtime class dictionary)
- items.components.post_progression_components.TreeStep — DECLARES_METHOD → items.components.post_progression_components.TreeStep.addRequiredUnlock (Runtime class dictionary)
- items.components.post_progression_components.TreeStep — DECLARES_METHOD → items.components.post_progression_components.TreeStep.readFromXML (Runtime class dictionary)
- items.components.post_progression_components.TreeStep — INHERITS → items.components.post_progression_components.SimpleItem (Runtime class __bases__)
- items.components.post_progression_components.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.post_progression_components.VehicleFilter — DECLARES_METHOD → items.components.post_progression_components.VehicleFilter._checkCompatibility (Runtime class dictionary)
- items.components.post_progression_components.VehicleFilter — DECLARES_METHOD → items.components.post_progression_components.VehicleFilter._getSubFilters (Runtime class dictionary)
- items.components.post_progression_components.VehicleFilter — DECLARES_METHOD → items.components.post_progression_components.VehicleFilter._getSubFiltersForVehType (Runtime class dictionary)
- items.components.post_progression_components.VehicleFilter — DECLARES_METHOD → items.components.post_progression_components.VehicleFilter._readVehicleFilterInfo (Runtime class dictionary)
- items.components.post_progression_components.VehicleFilter — DECLARES_METHOD → items.components.post_progression_components.VehicleFilter.checkCompatibility (Runtime class dictionary)
- items.components.post_progression_components.VehicleFilter — DECLARES_METHOD → items.components.post_progression_components.VehicleFilter.checkCompatibilityWithComponents (Runtime class dictionary)
- items.components.post_progression_components.VehicleFilter — DECLARES_METHOD → items.components.post_progression_components.VehicleFilter.checkCompatibilityWithVehType (Runtime class dictionary)
- items.components.post_progression_components.VehicleFilter — DECLARES_METHOD → items.components.post_progression_components.VehicleFilter.compatibleNations (Runtime class dictionary)
- items.components.post_progression_components.VehicleFilter — DECLARES_METHOD → items.components.post_progression_components.VehicleFilter.getLevelRange (Runtime class dictionary)
- items.components.post_progression_components.VehicleFilter — DECLARES_METHOD → items.components.post_progression_components.VehicleFilter.readVehicleFilter (Runtime class dictionary)
- items.components.post_progression_components.VehicleFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.post_progression_components — IMPORTS → ResMgr (Runtime module namespace reference)
- items.components.post_progression_components — IMPORTS → constants (Runtime module namespace reference)
- items.components.post_progression_components — IMPORTS → items._xml (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:08Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 57 relationships.
