# vehicle_filters runtime API

- Module: vehicle_filters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:21Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### vehicle_filters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BaseBooleanModel", 
    "BaseIncludeExcludeModel", 
    "BaseModel", 
    "BaseValueInIncludeExcludeModel", 
    "BaseValuesInIncludeExcludeModel", 
    "BooleanSchema", 
    "BurstModel", 
    "FILTERS_PATH", 
    "FilterModel", 
    "FilterValuesModel", 
    "GunTagsModel", 
    "IncludeExcludeSchema", 
    "LOG_ERROR", 
    "LevelModel", 
    "List", 
    "Optional", 
    "ResMgr", 
    "TagsModel", 
    "Type", 
    "Union", 
    "VehClassesModel", 
    "VehNamesModel", 
    "VehicleFiltersModel", 
    "_g_filters", 
    "absolute_import", 
    "checkIncludeExcludeValue", 
    "exceptions", 
    "fields", 
    "filterSchema", 
    "filterValuesSchema", 
    "getVehicleFilters", 
    "init", 
    "models", 
    "schemas", 
    "section2dict", 
    "typing", 
    "validate", 
    "vehicleFiltersSchema"
  ]
}

### vehicle_filters.BaseBooleanModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_isValue", 
    "value"
  ], 
  "bases": [
    "vehicle_filters.BaseModel"
  ]
}

### vehicle_filters.BaseBooleanModel._isValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.BaseBooleanModel"
}

### vehicle_filters.BaseIncludeExcludeModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "exclude", 
    "include"
  ], 
  "bases": [
    "vehicle_filters.BaseModel"
  ]
}

### vehicle_filters.BaseModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isVehicleMatch"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### vehicle_filters.BaseModel.isVehicleMatch

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.BaseModel"
}

### vehicle_filters.BaseValueInIncludeExcludeModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isValueIn"
  ], 
  "bases": [
    "vehicle_filters.BaseIncludeExcludeModel"
  ]
}

### vehicle_filters.BaseValueInIncludeExcludeModel._isValueIn

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.BaseValueInIncludeExcludeModel"
}

### vehicle_filters.BaseValuesInIncludeExcludeModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isValuesIn"
  ], 
  "bases": [
    "vehicle_filters.BaseIncludeExcludeModel"
  ]
}

### vehicle_filters.BaseValuesInIncludeExcludeModel._isValuesIn

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.BaseValuesInIncludeExcludeModel"
}

### vehicle_filters.BooleanSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### vehicle_filters.BurstModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isVehicleMatch"
  ], 
  "bases": [
    "vehicle_filters.BaseBooleanModel"
  ]
}

### vehicle_filters.BurstModel.isVehicleMatch

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.BurstModel"
}

### vehicle_filters.FILTERS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### vehicle_filters.FilterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "isVehicleMatch", 
    "name", 
    "values"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### vehicle_filters.FilterModel.isVehicleMatch

- Kind: method
- Signature: (self, vehDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.FilterModel"
}

### vehicle_filters.FilterValuesModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "burst", 
    "gunTags", 
    "isVehicleMatch", 
    "level", 
    "tags", 
    "vehClasses", 
    "vehNames"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### vehicle_filters.FilterValuesModel.isVehicleMatch

- Kind: method
- Signature: (self, vehDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.FilterValuesModel"
}

### vehicle_filters.GunTagsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isVehicleMatch"
  ], 
  "bases": [
    "vehicle_filters.BaseValuesInIncludeExcludeModel"
  ]
}

### vehicle_filters.GunTagsModel.isVehicleMatch

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.GunTagsModel"
}

### vehicle_filters.IncludeExcludeSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### vehicle_filters.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_filters.LevelModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isVehicleMatch"
  ], 
  "bases": [
    "vehicle_filters.BaseValueInIncludeExcludeModel"
  ]
}

### vehicle_filters.LevelModel.isVehicleMatch

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.LevelModel"
}

### vehicle_filters.List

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

### vehicle_filters.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_filters.ResMgr.addToCache

- Kind: method
- Signature: (ftPath, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.ResMgr"
}

### vehicle_filters.ResMgr.findFirstPathOccurrence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.ResMgr"
}

### vehicle_filters.ResMgr.isInCache

- Kind: method
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.ResMgr"
}

### vehicle_filters.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.ResMgr"
}

### vehicle_filters.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.ResMgr"
}

### vehicle_filters.TagsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isVehicleMatch"
  ], 
  "bases": [
    "vehicle_filters.BaseValuesInIncludeExcludeModel"
  ]
}

### vehicle_filters.TagsModel.isVehicleMatch

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.TagsModel"
}

### vehicle_filters.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

### vehicle_filters.VehClassesModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isVehicleMatch"
  ], 
  "bases": [
    "vehicle_filters.BaseValueInIncludeExcludeModel"
  ]
}

### vehicle_filters.VehClassesModel.isVehicleMatch

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.VehClassesModel"
}

### vehicle_filters.VehNamesModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isVehicleMatch"
  ], 
  "bases": [
    "vehicle_filters.BaseValueInIncludeExcludeModel"
  ]
}

### vehicle_filters.VehNamesModel.isVehicleMatch

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.VehNamesModel"
}

### vehicle_filters.VehicleFiltersModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_filterByNames", 
    "filters", 
    "getFilter", 
    "getFilterNames", 
    "isVehicleMatchByFilter"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### vehicle_filters.VehicleFiltersModel.getFilter

- Kind: method
- Signature: (self, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.VehicleFiltersModel"
}

### vehicle_filters.VehicleFiltersModel.getFilterNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.VehicleFiltersModel"
}

### vehicle_filters.VehicleFiltersModel.isVehicleMatchByFilter

- Kind: method
- Signature: (self, filterName, vehDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_filters.VehicleFiltersModel"
}

### vehicle_filters.checkIncludeExcludeValue

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_filters.getVehicleFilters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_filters.init

- Kind: function
- Signature: ()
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

- vehicle_filters.BaseBooleanModel — DECLARES_METHOD → vehicle_filters.BaseBooleanModel._isValue (Runtime class dictionary)
- vehicle_filters.BaseBooleanModel — INHERITS → vehicle_filters.BaseModel (Runtime class __bases__)
- vehicle_filters.BaseIncludeExcludeModel — INHERITS → vehicle_filters.BaseModel (Runtime class __bases__)
- vehicle_filters.BaseModel — DECLARES_METHOD → vehicle_filters.BaseModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters.BaseModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- vehicle_filters.BaseValueInIncludeExcludeModel — DECLARES_METHOD → vehicle_filters.BaseValueInIncludeExcludeModel._isValueIn (Runtime class dictionary)
- vehicle_filters.BaseValueInIncludeExcludeModel — INHERITS → vehicle_filters.BaseIncludeExcludeModel (Runtime class __bases__)
- vehicle_filters.BaseValuesInIncludeExcludeModel — DECLARES_METHOD → vehicle_filters.BaseValuesInIncludeExcludeModel._isValuesIn (Runtime class dictionary)
- vehicle_filters.BaseValuesInIncludeExcludeModel — INHERITS → vehicle_filters.BaseIncludeExcludeModel (Runtime class __bases__)
- vehicle_filters.BooleanSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- vehicle_filters.BurstModel — DECLARES_METHOD → vehicle_filters.BurstModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters.BurstModel — INHERITS → vehicle_filters.BaseBooleanModel (Runtime class __bases__)
- vehicle_filters.FilterModel — DECLARES_METHOD → vehicle_filters.FilterModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters.FilterModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- vehicle_filters.FilterValuesModel — DECLARES_METHOD → vehicle_filters.FilterValuesModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters.FilterValuesModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- vehicle_filters.GunTagsModel — DECLARES_METHOD → vehicle_filters.GunTagsModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters.GunTagsModel — INHERITS → vehicle_filters.BaseValuesInIncludeExcludeModel (Runtime class __bases__)
- vehicle_filters.IncludeExcludeSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- vehicle_filters.LevelModel — DECLARES_METHOD → vehicle_filters.LevelModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters.LevelModel — INHERITS → vehicle_filters.BaseValueInIncludeExcludeModel (Runtime class __bases__)
- vehicle_filters.List — INHERITS → __builtin__.list (Runtime class __bases__)
- vehicle_filters.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- vehicle_filters.ResMgr — DECLARES_METHOD → vehicle_filters.ResMgr.addToCache (Runtime class dictionary)
- vehicle_filters.ResMgr — DECLARES_METHOD → vehicle_filters.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- vehicle_filters.ResMgr — DECLARES_METHOD → vehicle_filters.ResMgr.isInCache (Runtime class dictionary)
- vehicle_filters.ResMgr — DECLARES_METHOD → vehicle_filters.ResMgr.openSection (Runtime class dictionary)
- vehicle_filters.ResMgr — DECLARES_METHOD → vehicle_filters.ResMgr.purge (Runtime class dictionary)
- vehicle_filters.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_filters.TagsModel — DECLARES_METHOD → vehicle_filters.TagsModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters.TagsModel — INHERITS → vehicle_filters.BaseValuesInIncludeExcludeModel (Runtime class __bases__)
- vehicle_filters.Type — INHERITS → typing.Generic (Runtime class __bases__)
- vehicle_filters.VehClassesModel — DECLARES_METHOD → vehicle_filters.VehClassesModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters.VehClassesModel — INHERITS → vehicle_filters.BaseValueInIncludeExcludeModel (Runtime class __bases__)
- vehicle_filters.VehNamesModel — DECLARES_METHOD → vehicle_filters.VehNamesModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters.VehNamesModel — INHERITS → vehicle_filters.BaseValueInIncludeExcludeModel (Runtime class __bases__)
- vehicle_filters.VehicleFiltersModel — DECLARES_METHOD → vehicle_filters.VehicleFiltersModel.getFilter (Runtime class dictionary)
- vehicle_filters.VehicleFiltersModel — DECLARES_METHOD → vehicle_filters.VehicleFiltersModel.getFilterNames (Runtime class dictionary)
- vehicle_filters.VehicleFiltersModel — DECLARES_METHOD → vehicle_filters.VehicleFiltersModel.isVehicleMatchByFilter (Runtime class dictionary)
- vehicle_filters.VehicleFiltersModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- vehicle_filters — IMPORTS → dict2model.exceptions (Runtime module namespace reference)
- vehicle_filters — IMPORTS → dict2model.fields (Runtime module namespace reference)
- vehicle_filters — IMPORTS → dict2model.models (Runtime module namespace reference)
- vehicle_filters — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- vehicle_filters — IMPORTS → dict2model.validate (Runtime module namespace reference)
- vehicle_filters — IMPORTS → section2dict (Runtime module namespace reference)
- vehicle_filters — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:21Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 47 relationships.
