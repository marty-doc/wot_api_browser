# gui.armor_flashlight.config runtime API

- Module: gui.armor_flashlight.config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:43Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### gui.armor_flashlight.config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ArmorPiercingColorsSchemaModel", 
    "BattleReplay", 
    "ColorModel", 
    "ColorSchemaModel", 
    "ConfigModel", 
    "DefaultResolutionByPostProcessingModel", 
    "DistanceConfigModel", 
    "LOG_ERROR", 
    "PatternModel", 
    "ResMgr", 
    "ResolutionModel", 
    "ValidationError", 
    "_CONFIG_PATH", 
    "_DEFAULT_RESOLUTION_INDEX", 
    "_armorPiercingColorsSchema", 
    "_colorSchemaSchema", 
    "_config", 
    "_configSchema", 
    "_defaultResolutionByPostProcessingSchema", 
    "_distanceConfigSchema", 
    "_patternSchema", 
    "_resolutionSchema", 
    "_validateColorSchemasNames", 
    "_validateMaxResolutionNames", 
    "_validatePatternsNames", 
    "_validateResolutionNames", 
    "_validateUniqueNames", 
    "colorSchema", 
    "fields", 
    "getConfig", 
    "isFeatureEnabled", 
    "models", 
    "schemas", 
    "section2dict", 
    "serverConfigSchema", 
    "typing", 
    "validate"
  ]
}

### gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_reprArgs", 
    "greatPierced", 
    "littlePierced", 
    "notPierced", 
    "toFloats"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel.toFloats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.ColorModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ColorModel__blue", 
    "_ColorModel__green", 
    "_ColorModel__red", 
    "_reprArgs", 
    "alpha", 
    "blue", 
    "code", 
    "green", 
    "red", 
    "toFloats"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.armor_flashlight.config.ColorModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.ColorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/extensions/color.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.ColorModel.blue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.config.ColorModel"
}

### gui.armor_flashlight.config.ColorModel.green

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.config.ColorModel"
}

### gui.armor_flashlight.config.ColorModel.red

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.config.ColorModel"
}

### gui.armor_flashlight.config.ColorModel.toFloats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.ColorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/extensions/color.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.ColorSchemaModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_reprArgs", 
    "colorBlindness", 
    "name", 
    "normal"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.armor_flashlight.config.ColorSchemaModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.ColorSchemaModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.ConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_getDefaultResolutionByPostProcessing", 
    "_getResolutionIndexByName", 
    "_reprArgs", 
    "aimingCircleAdjustment", 
    "alphaByDist", 
    "appearanceDurationByDist", 
    "borderSmoothness", 
    "colorSchemas", 
    "defaultResolutionByPostProcessing", 
    "fadeoffFactorWhenNotAimed", 
    "getDistanceConfigTupleList", 
    "getPatternByIndex", 
    "getResolutionDownscaleByIndex", 
    "getResolutionIndexByPostProcessing", 
    "getSchemaColorFloatsByIndex", 
    "maxSizePercentOfWindow", 
    "noiseIntensityMultiplier", 
    "patterns", 
    "radiusByDist", 
    "resolutions", 
    "smoothnessInAimingCircleAdjustment", 
    "textureTilingFactor"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.armor_flashlight.config.ConfigModel._getDefaultResolutionByPostProcessing

- Kind: method
- Signature: (self, postProcessingLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.ConfigModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProcessingLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.ConfigModel._getResolutionIndexByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.ConfigModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.ConfigModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.ConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.ConfigModel.getDistanceConfigTupleList

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.ConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.ConfigModel.getPatternByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.ConfigModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.ConfigModel.getResolutionDownscaleByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.ConfigModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.ConfigModel.getResolutionIndexByPostProcessing

- Kind: method
- Signature: (self, postProcessingLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.ConfigModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProcessingLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.ConfigModel.getSchemaColorFloatsByIndex

- Kind: method
- Signature: (self, index, isColorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.ConfigModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "isColorBlind"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.DefaultResolutionByPostProcessingModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_reprArgs", 
    "maxResolutionName", 
    "postProcessingLevel"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.armor_flashlight.config.DefaultResolutionByPostProcessingModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.DefaultResolutionByPostProcessingModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.DistanceConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_reprArgs", 
    "distance", 
    "getTuple", 
    "sortedByDist", 
    "value"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.armor_flashlight.config.DistanceConfigModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.DistanceConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.DistanceConfigModel.getTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.DistanceConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.DistanceConfigModel.sortedByDist

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.DistanceConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.armor_flashlight.config.PatternModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_reprArgs", 
    "name", 
    "texturePath"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.armor_flashlight.config.PatternModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.PatternModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.ResolutionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_reprArgs", 
    "downscale", 
    "name"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.armor_flashlight.config.ResolutionModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.config.ResolutionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.ValidationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.armor_flashlight.config._CONFIG_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.armor_flashlight.config._DEFAULT_RESOLUTION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.armor_flashlight.config._config

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.armor_flashlight.config._validateColorSchemasNames

- Kind: function
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config._validateMaxResolutionNames

- Kind: function
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config._validatePatternsNames

- Kind: function
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config._validateResolutionNames

- Kind: function
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config._validateUniqueNames

- Kind: function
- Signature: (items, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "items", 
      "itemType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.getConfig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.config.isFeatureEnabled

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 418, 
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

- gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel — DECLARES_METHOD → gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel._reprArgs (Runtime class dictionary)
- gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel — DECLARES_METHOD → gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel.toFloats (Runtime class dictionary)
- gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.armor_flashlight.config.ColorModel — DECLARES_METHOD → gui.armor_flashlight.config.ColorModel._reprArgs (Runtime class dictionary)
- gui.armor_flashlight.config.ColorModel — DECLARES_METHOD → gui.armor_flashlight.config.ColorModel.toFloats (Runtime class dictionary)
- gui.armor_flashlight.config.ColorModel — DECLARES_PROPERTY → gui.armor_flashlight.config.ColorModel.blue (Runtime property descriptor)
- gui.armor_flashlight.config.ColorModel — DECLARES_PROPERTY → gui.armor_flashlight.config.ColorModel.green (Runtime property descriptor)
- gui.armor_flashlight.config.ColorModel — DECLARES_PROPERTY → gui.armor_flashlight.config.ColorModel.red (Runtime property descriptor)
- gui.armor_flashlight.config.ColorModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.armor_flashlight.config.ColorSchemaModel — DECLARES_METHOD → gui.armor_flashlight.config.ColorSchemaModel._reprArgs (Runtime class dictionary)
- gui.armor_flashlight.config.ColorSchemaModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.armor_flashlight.config.ConfigModel — DECLARES_METHOD → gui.armor_flashlight.config.ConfigModel._getDefaultResolutionByPostProcessing (Runtime class dictionary)
- gui.armor_flashlight.config.ConfigModel — DECLARES_METHOD → gui.armor_flashlight.config.ConfigModel._getResolutionIndexByName (Runtime class dictionary)
- gui.armor_flashlight.config.ConfigModel — DECLARES_METHOD → gui.armor_flashlight.config.ConfigModel._reprArgs (Runtime class dictionary)
- gui.armor_flashlight.config.ConfigModel — DECLARES_METHOD → gui.armor_flashlight.config.ConfigModel.getDistanceConfigTupleList (Runtime class dictionary)
- gui.armor_flashlight.config.ConfigModel — DECLARES_METHOD → gui.armor_flashlight.config.ConfigModel.getPatternByIndex (Runtime class dictionary)
- gui.armor_flashlight.config.ConfigModel — DECLARES_METHOD → gui.armor_flashlight.config.ConfigModel.getResolutionDownscaleByIndex (Runtime class dictionary)
- gui.armor_flashlight.config.ConfigModel — DECLARES_METHOD → gui.armor_flashlight.config.ConfigModel.getResolutionIndexByPostProcessing (Runtime class dictionary)
- gui.armor_flashlight.config.ConfigModel — DECLARES_METHOD → gui.armor_flashlight.config.ConfigModel.getSchemaColorFloatsByIndex (Runtime class dictionary)
- gui.armor_flashlight.config.ConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.armor_flashlight.config.DefaultResolutionByPostProcessingModel — DECLARES_METHOD → gui.armor_flashlight.config.DefaultResolutionByPostProcessingModel._reprArgs (Runtime class dictionary)
- gui.armor_flashlight.config.DefaultResolutionByPostProcessingModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.armor_flashlight.config.DistanceConfigModel — DECLARES_METHOD → gui.armor_flashlight.config.DistanceConfigModel._reprArgs (Runtime class dictionary)
- gui.armor_flashlight.config.DistanceConfigModel — DECLARES_METHOD → gui.armor_flashlight.config.DistanceConfigModel.getTuple (Runtime class dictionary)
- gui.armor_flashlight.config.DistanceConfigModel — DECLARES_METHOD → gui.armor_flashlight.config.DistanceConfigModel.sortedByDist (Runtime class dictionary)
- gui.armor_flashlight.config.DistanceConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.armor_flashlight.config.PatternModel — DECLARES_METHOD → gui.armor_flashlight.config.PatternModel._reprArgs (Runtime class dictionary)
- gui.armor_flashlight.config.PatternModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.armor_flashlight.config.ResolutionModel — DECLARES_METHOD → gui.armor_flashlight.config.ResolutionModel._reprArgs (Runtime class dictionary)
- gui.armor_flashlight.config.ResolutionModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.armor_flashlight.config.ValidationError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.armor_flashlight.config — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.armor_flashlight.config — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.armor_flashlight.config — IMPORTS → dict2model.fields (Runtime module namespace reference)
- gui.armor_flashlight.config — IMPORTS → dict2model.models (Runtime module namespace reference)
- gui.armor_flashlight.config — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- gui.armor_flashlight.config — IMPORTS → dict2model.validate (Runtime module namespace reference)
- gui.armor_flashlight.config — IMPORTS → section2dict (Runtime module namespace reference)
- gui.armor_flashlight.config — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:43Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 39 relationships.
