# items.components.post_progression_components runtime API

- Module: items.components.post_progression_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:43Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### items.components.post_progression_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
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
  "attribute_count": 6, 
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
  "attribute_count": 12, 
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
  "owner_class": "items.components.post_progression_components.ActionItem"
}

### items.components.post_progression_components.ActionItem.readFromXML

- Kind: method
- Signature: (self, xmlCtx, section, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.ActionItem"
}

### items.components.post_progression_components.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "attribute_count": 20, 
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
  "attribute_count": 7, 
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
  "owner_class": "items.components.post_progression_components.Modification"
}

### items.components.post_progression_components.PAIR_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 8, 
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
  "owner_class": "items.components.post_progression_components.PairModification"
}

### items.components.post_progression_components.PairModification.readFromXML

- Kind: method
- Signature: (self, xmlCtx, section, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.PairModification"
}

### items.components.post_progression_components.PostProgressionCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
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
  "owner_class": "items.components.post_progression_components.PostProgressionCache"
}

### items.components.post_progression_components.PostProgressionCache._readPrices

- Kind: method
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.PostProgressionCache"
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
  "owner_class": "items.components.post_progression_components.PostProgressionCache"
}

### items.components.post_progression_components.PostProgressionCache.getChildActions

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.PostProgressionCache"
}

### items.components.post_progression_components.PostProgressionCache.getModificationByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.PostProgressionCache"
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
  "attribute_count": 5, 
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
  "owner_class": "items.components.post_progression_components.ProgressionFeature"
}

### items.components.post_progression_components.ProgressionTree

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "items.components.post_progression_components.ProgressionTree"
}

### items.components.post_progression_components.ProgressionTree.readFromXML

- Kind: method
- Signature: (self, xmlCtx, section, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.ProgressionTree"
}

### items.components.post_progression_components.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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
  "attribute_count": 6, 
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
  "owner_class": "items.components.post_progression_components.SimpleItem"
}

### items.components.post_progression_components.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "attribute_count": 8, 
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
  "attribute_count": 17, 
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
  "owner_class": "items.components.post_progression_components.TreeStep"
}

### items.components.post_progression_components.TreeStep.addRequiredUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.TreeStep"
}

### items.components.post_progression_components.TreeStep.readFromXML

- Kind: method
- Signature: (self, xmlCtx, section, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.TreeStep"
}

### items.components.post_progression_components.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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
  "attribute_count": 15, 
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
  "owner_class": "items.components.post_progression_components.VehicleFilter"
}

### items.components.post_progression_components.VehicleFilter._getSubFilters

- Kind: method
- Signature: (filters, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter"
}

### items.components.post_progression_components.VehicleFilter._getSubFiltersForVehType

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter"
}

### items.components.post_progression_components.VehicleFilter._readVehicleFilterInfo

- Kind: method
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter"
}

### items.components.post_progression_components.VehicleFilter.checkCompatibility

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter"
}

### items.components.post_progression_components.VehicleFilter.checkCompatibilityWithComponents

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter"
}

### items.components.post_progression_components.VehicleFilter.checkCompatibilityWithVehType

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter"
}

### items.components.post_progression_components.VehicleFilter.compatibleNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter"
}

### items.components.post_progression_components.VehicleFilter.getLevelRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter"
}

### items.components.post_progression_components.VehicleFilter.readVehicleFilter

- Kind: method
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.post_progression_components.VehicleFilter"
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
  "callable": true
}

### items.components.post_progression_components.getFeatures

- Kind: function
- Signature: (actionCDs, vppCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.components.post_progression_components.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.components.post_progression_components.parseActionCompDescr

- Kind: function
- Signature: (compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.components.post_progression_components.readKpi

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.components.post_progression_components.readModifiers

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.components.post_progression_components.unpackActiveModifications

- Kind: function
- Signature: (actionCDs, vppCache, treeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.components.post_progression_components.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:32:43Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 57 relationships.
