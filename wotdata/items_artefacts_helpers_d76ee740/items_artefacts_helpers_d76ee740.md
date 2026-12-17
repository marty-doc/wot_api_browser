# items.artefacts_helpers runtime API

- Module: items.artefacts_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:47Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### items.artefacts_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ComponentFilter", 
    "Dict", 
    "ITEM_TYPES", 
    "ITEM_TYPE_NAMES", 
    "List", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "Optional", 
    "Set", 
    "SubFilter", 
    "TYPE_CHECKING", 
    "Tuple", 
    "VehicleFilter", 
    "_ArtefactFilter", 
    "_readAggregateKPI", 
    "_readKpiValue", 
    "_readTags", 
    "_vehicleFilterItemTypes", 
    "_xml", 
    "absolute_import", 
    "nations", 
    "readKpi", 
    "viewitems"
  ]
}

### items.artefacts_helpers.ComponentFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_readComponentFilterInfo", 
    "filterTags", 
    "isItemCompatible", 
    "maxLevel", 
    "minLevel", 
    "readComponentFilter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts_helpers.ComponentFilter._readComponentFilterInfo

- Kind: method
- Signature: (ctx, section, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.ComponentFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "section", 
      "itemTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.artefacts_helpers.ComponentFilter.filterTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts_helpers.ComponentFilter"
}

### items.artefacts_helpers.ComponentFilter.isItemCompatible

- Kind: method
- Signature: (self, itemDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.ComponentFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.artefacts_helpers.ComponentFilter.maxLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts_helpers.ComponentFilter"
}

### items.artefacts_helpers.ComponentFilter.minLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts_helpers.ComponentFilter"
}

### items.artefacts_helpers.ComponentFilter.readComponentFilter

- Kind: method
- Signature: (ctx, section, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.ComponentFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "section", 
      "itemTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.artefacts_helpers.Dict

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

### items.artefacts_helpers.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### items.artefacts_helpers.List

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

### items.artefacts_helpers.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.artefacts_helpers.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.artefacts_helpers.Set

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

### items.artefacts_helpers.SubFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_readSubFilterInfo", 
    "isComponentsCompatible", 
    "isVehTypeCompatible", 
    "nationIDs", 
    "readSubFilter", 
    "vehTypeFilter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts_helpers.SubFilter._readSubFilterInfo

- Kind: method
- Signature: (xmlCtx, filterSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.SubFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "filterSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.artefacts_helpers.SubFilter.isComponentsCompatible

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.SubFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.artefacts_helpers.SubFilter.isVehTypeCompatible

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.SubFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.artefacts_helpers.SubFilter.nationIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts_helpers.SubFilter"
}

### items.artefacts_helpers.SubFilter.readSubFilter

- Kind: method
- Signature: (xmlCtx, filterSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.SubFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "filterSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.artefacts_helpers.SubFilter.vehTypeFilter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts_helpers.SubFilter"
}

### items.artefacts_helpers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.artefacts_helpers.Tuple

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

### items.artefacts_helpers.VehicleFilter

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

### items.artefacts_helpers.VehicleFilter._checkCompatibility

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.VehicleFilter", 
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

### items.artefacts_helpers.VehicleFilter._getSubFilters

- Kind: method
- Signature: (filters, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.VehicleFilter", 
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

### items.artefacts_helpers.VehicleFilter._getSubFiltersForVehType

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.VehicleFilter", 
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

### items.artefacts_helpers.VehicleFilter._readVehicleFilterInfo

- Kind: method
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.VehicleFilter", 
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

### items.artefacts_helpers.VehicleFilter.checkCompatibility

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.VehicleFilter", 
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

### items.artefacts_helpers.VehicleFilter.checkCompatibilityWithComponents

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.VehicleFilter", 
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

### items.artefacts_helpers.VehicleFilter.checkCompatibilityWithVehType

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.VehicleFilter", 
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

### items.artefacts_helpers.VehicleFilter.compatibleNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.VehicleFilter", 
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

### items.artefacts_helpers.VehicleFilter.getLevelRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.VehicleFilter", 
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

### items.artefacts_helpers.VehicleFilter.readVehicleFilter

- Kind: method
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers.VehicleFilter", 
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

### items.artefacts_helpers._ArtefactFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "inActive", 
    "inInstalled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts_helpers._ArtefactFilter.inActive

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers._ArtefactFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.artefacts_helpers._ArtefactFilter.inInstalled

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts_helpers._ArtefactFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.artefacts_helpers._readAggregateKPI

- Kind: function
- Signature: (xmlCtx, section, kpiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "kpiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.artefacts_helpers._readKpiValue

- Kind: function
- Signature: (xmlCtx, section, kpiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "kpiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts_helpers.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.artefacts_helpers._readTags

- Kind: function
- Signature: (xmlCtx, section, subsectionName, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "itemTypeName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/shared_readers.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.artefacts_helpers.readKpi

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

### items.artefacts_helpers.viewitems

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

- items.artefacts_helpers.ComponentFilter — DECLARES_METHOD → items.artefacts_helpers.ComponentFilter._readComponentFilterInfo (Runtime class dictionary)
- items.artefacts_helpers.ComponentFilter — DECLARES_METHOD → items.artefacts_helpers.ComponentFilter.isItemCompatible (Runtime class dictionary)
- items.artefacts_helpers.ComponentFilter — DECLARES_METHOD → items.artefacts_helpers.ComponentFilter.readComponentFilter (Runtime class dictionary)
- items.artefacts_helpers.ComponentFilter — DECLARES_PROPERTY → items.artefacts_helpers.ComponentFilter.filterTags (Runtime property descriptor)
- items.artefacts_helpers.ComponentFilter — DECLARES_PROPERTY → items.artefacts_helpers.ComponentFilter.maxLevel (Runtime property descriptor)
- items.artefacts_helpers.ComponentFilter — DECLARES_PROPERTY → items.artefacts_helpers.ComponentFilter.minLevel (Runtime property descriptor)
- items.artefacts_helpers.ComponentFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts_helpers.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.artefacts_helpers.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.artefacts_helpers.List — INHERITS → __builtin__.list (Runtime class __bases__)
- items.artefacts_helpers.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- items.artefacts_helpers.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- items.artefacts_helpers.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- items.artefacts_helpers.SubFilter — DECLARES_METHOD → items.artefacts_helpers.SubFilter._readSubFilterInfo (Runtime class dictionary)
- items.artefacts_helpers.SubFilter — DECLARES_METHOD → items.artefacts_helpers.SubFilter.isComponentsCompatible (Runtime class dictionary)
- items.artefacts_helpers.SubFilter — DECLARES_METHOD → items.artefacts_helpers.SubFilter.isVehTypeCompatible (Runtime class dictionary)
- items.artefacts_helpers.SubFilter — DECLARES_METHOD → items.artefacts_helpers.SubFilter.readSubFilter (Runtime class dictionary)
- items.artefacts_helpers.SubFilter — DECLARES_PROPERTY → items.artefacts_helpers.SubFilter.nationIDs (Runtime property descriptor)
- items.artefacts_helpers.SubFilter — DECLARES_PROPERTY → items.artefacts_helpers.SubFilter.vehTypeFilter (Runtime property descriptor)
- items.artefacts_helpers.SubFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts_helpers.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.artefacts_helpers.VehicleFilter — DECLARES_METHOD → items.artefacts_helpers.VehicleFilter._checkCompatibility (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter — DECLARES_METHOD → items.artefacts_helpers.VehicleFilter._getSubFilters (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter — DECLARES_METHOD → items.artefacts_helpers.VehicleFilter._getSubFiltersForVehType (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter — DECLARES_METHOD → items.artefacts_helpers.VehicleFilter._readVehicleFilterInfo (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter — DECLARES_METHOD → items.artefacts_helpers.VehicleFilter.checkCompatibility (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter — DECLARES_METHOD → items.artefacts_helpers.VehicleFilter.checkCompatibilityWithComponents (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter — DECLARES_METHOD → items.artefacts_helpers.VehicleFilter.checkCompatibilityWithVehType (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter — DECLARES_METHOD → items.artefacts_helpers.VehicleFilter.compatibleNations (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter — DECLARES_METHOD → items.artefacts_helpers.VehicleFilter.getLevelRange (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter — DECLARES_METHOD → items.artefacts_helpers.VehicleFilter.readVehicleFilter (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts_helpers._ArtefactFilter — DECLARES_METHOD → items.artefacts_helpers._ArtefactFilter.inActive (Runtime class dictionary)
- items.artefacts_helpers._ArtefactFilter — DECLARES_METHOD → items.artefacts_helpers._ArtefactFilter.inInstalled (Runtime class dictionary)
- items.artefacts_helpers._ArtefactFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts_helpers — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- items.artefacts_helpers — IMPORTS → items._xml (Runtime module namespace reference)
- items.artefacts_helpers — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:47Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 38 relationships.
