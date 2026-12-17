# gui.shared.utils.graphics runtime API

- Module: gui.shared.utils.graphics
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:12Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### gui.shared.utils.graphics

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "BigWorld", 
    "BorderlessSize", 
    "CONST_CONTAINER", 
    "GRAPHICS_SETTINGS", 
    "GRAPHICS_SETTINGS_STATUS", 
    "GraphicSetting", 
    "MIN_COLOR_DEPTH", 
    "MIN_SCREEN_HEIGHT", 
    "MIN_SCREEN_WIDTH", 
    "SCALE_PREFIX", 
    "VideoMode", 
    "WindowSize", 
    "_GraphicsStatus", 
    "absolute_import", 
    "division", 
    "getGraphicSettingColorSettingsFiletersImages", 
    "getGraphicSettingImages", 
    "getGraphicsEngineValue", 
    "getGraphicsPresets", 
    "getGraphicsPresetsIndices", 
    "getGraphicsSetting", 
    "getInterfaceScalesList", 
    "getNativeResolutionIndex", 
    "getResolution", 
    "getStatus", 
    "getSuitableBorderlessSizes", 
    "getSuitableVideoModes", 
    "getSuitableWindowSizes", 
    "isGammaSupported", 
    "isLowPreset", 
    "isRendererPipelineDeferred", 
    "isVideoModeSuitable", 
    "math", 
    "namedtuple", 
    "old_div", 
    "onInterfaceScaleChanged", 
    "range"
  ]
}

### gui.shared.utils.graphics.BorderlessSize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BorderlessSize(behaviour, posX, posY, width, height, monitor)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "behaviour", 
    "height", 
    "monitor", 
    "posX", 
    "posY", 
    "width"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.graphics.BorderlessSize._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.BorderlessSize", 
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

### gui.shared.utils.graphics.BorderlessSize._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BorderlessSize object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.BorderlessSize", 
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

### gui.shared.utils.graphics.BorderlessSize._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BorderlessSize object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.BorderlessSize", 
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

### gui.shared.utils.graphics.BorderlessSize.behaviour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.BorderlessSize"
}

### gui.shared.utils.graphics.BorderlessSize.height

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.BorderlessSize"
}

### gui.shared.utils.graphics.BorderlessSize.monitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.BorderlessSize"
}

### gui.shared.utils.graphics.BorderlessSize.posX

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.BorderlessSize"
}

### gui.shared.utils.graphics.BorderlessSize.posY

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.BorderlessSize"
}

### gui.shared.utils.graphics.BorderlessSize.width

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.BorderlessSize"
}

### gui.shared.utils.graphics.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.graphics.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.GRAPHICS_SETTINGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "COLOR_GRADING_TECHNIQUE", 
    "CUSTOM_AA_MODE", 
    "DECOR_LEVEL", 
    "DRR_AUTOSCALER_ENABLED", 
    "EFFECTS_QUALITY", 
    "FAR_PLANE", 
    "FLORA_QUALITY", 
    "HAVOK_ENABLED", 
    "HAVOK_QUALITY", 
    "INCREASE_EFFECTS_CONTRAST_ENABLED", 
    "LIGHTING_QUALITY", 
    "MOTION_BLUR_QUALITY", 
    "MSAA_QUALITY", 
    "OBJECT_LOD", 
    "POST_PROCESSING_QUALITY", 
    "RENDER_PIPELINE_QUALITY", 
    "SEMITRANSPARENT_LEAVES_ENABLED", 
    "SHADER_DEBUG", 
    "SHADOWS_QUALITY", 
    "SNIPER_MODE_EFFECTS_QUALITY", 
    "SNIPER_MODE_GRASS_ENABLED", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_MODE_TERRAIN_TESSELLATION_ENABLED", 
    "SPEEDTREE_QUALITY", 
    "TERRAIN_QUALITY", 
    "TERRAIN_TESSELLATION_ENABLED", 
    "TEXTURE_QUALITY", 
    "TRACK_PHYSICS_QUALITY", 
    "VEHICLE_DUST_ENABLED", 
    "VEHICLE_TRACES_ENABLED", 
    "VISIBILITY_TUNNEL", 
    "WATER_QUALITY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.utils.graphics.GRAPHICS_SETTINGS_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MAJOR_CHANGED", 
    "MINOR_CHANGED", 
    "NONE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.utils.graphics.GraphicSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GraphicSetting(label, value, options, hint, advanced, needRestart, isArray, delayed)

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "advanced", 
    "delayed", 
    "hint", 
    "isArray", 
    "label", 
    "needRestart", 
    "options", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.graphics.GraphicSetting._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.GraphicSetting", 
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

### gui.shared.utils.graphics.GraphicSetting._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GraphicSetting object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.GraphicSetting", 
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

### gui.shared.utils.graphics.GraphicSetting._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GraphicSetting object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.GraphicSetting", 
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

### gui.shared.utils.graphics.GraphicSetting.advanced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.GraphicSetting"
}

### gui.shared.utils.graphics.GraphicSetting.delayed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.GraphicSetting"
}

### gui.shared.utils.graphics.GraphicSetting.hint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.GraphicSetting"
}

### gui.shared.utils.graphics.GraphicSetting.isArray

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.GraphicSetting"
}

### gui.shared.utils.graphics.GraphicSetting.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.GraphicSetting"
}

### gui.shared.utils.graphics.GraphicSetting.needRestart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.GraphicSetting"
}

### gui.shared.utils.graphics.GraphicSetting.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.GraphicSetting"
}

### gui.shared.utils.graphics.GraphicSetting.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.GraphicSetting"
}

### gui.shared.utils.graphics.MIN_COLOR_DEPTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.graphics.MIN_SCREEN_HEIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.graphics.MIN_SCREEN_WIDTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.graphics.VideoMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VideoMode(index, width, height, colorDepth, label, refreshRate)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "colorDepth", 
    "height", 
    "index", 
    "label", 
    "refreshRate", 
    "width"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.graphics.VideoMode._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.VideoMode", 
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

### gui.shared.utils.graphics.VideoMode._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VideoMode object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.VideoMode", 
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

### gui.shared.utils.graphics.VideoMode._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VideoMode object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.VideoMode", 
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

### gui.shared.utils.graphics.VideoMode.colorDepth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.VideoMode"
}

### gui.shared.utils.graphics.VideoMode.height

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.VideoMode"
}

### gui.shared.utils.graphics.VideoMode.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.VideoMode"
}

### gui.shared.utils.graphics.VideoMode.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.VideoMode"
}

### gui.shared.utils.graphics.VideoMode.refreshRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.VideoMode"
}

### gui.shared.utils.graphics.VideoMode.width

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.VideoMode"
}

### gui.shared.utils.graphics.WindowSize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

WindowSize(width, height, refreshRate)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "height", 
    "refreshRate", 
    "width"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.graphics.WindowSize._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.WindowSize", 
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

### gui.shared.utils.graphics.WindowSize._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new WindowSize object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.WindowSize", 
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

### gui.shared.utils.graphics.WindowSize._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new WindowSize object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.WindowSize", 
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

### gui.shared.utils.graphics.WindowSize.height

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.WindowSize"
}

### gui.shared.utils.graphics.WindowSize.refreshRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.WindowSize"
}

### gui.shared.utils.graphics.WindowSize.width

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.WindowSize"
}

### gui.shared.utils.graphics._GraphicsStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isReset", 
    "isShowWarning", 
    "markProcessed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.graphics._GraphicsStatus.isReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics._GraphicsStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics._GraphicsStatus.isShowWarning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics._GraphicsStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics._GraphicsStatus.markProcessed

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics._GraphicsStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.getGraphicSettingColorSettingsFiletersImages

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.getGraphicSettingImages

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.getGraphicsEngineValue

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.getGraphicsPresets

- Kind: function
- Signature: (presetIdx=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "presetIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.getGraphicsPresetsIndices

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.getGraphicsSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.getInterfaceScalesList

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "size", 
      "powerOfTwo"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.getNativeResolutionIndex

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.getResolution

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.getStatus

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.getSuitableBorderlessSizes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.getSuitableVideoModes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.getSuitableWindowSizes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.isGammaSupported

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.isLowPreset

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.isRendererPipelineDeferred

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.isVideoModeSuitable

- Kind: function
- Signature: (mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.namedtuple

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

### gui.shared.utils.graphics.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/past/utils/__init__.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.onInterfaceScaleChanged

- Kind: function
- Signature: (scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "scale"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.shared.utils.graphics.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.graphics.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.graphics.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.range"
}

### gui.shared.utils.graphics.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.range"
}

### gui.shared.utils.graphics.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.graphics.range"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.graphics.BorderlessSize — DECLARES_METHOD → gui.shared.utils.graphics.BorderlessSize._asdict (Runtime class dictionary)
- gui.shared.utils.graphics.BorderlessSize — DECLARES_METHOD → gui.shared.utils.graphics.BorderlessSize._make (Runtime class dictionary)
- gui.shared.utils.graphics.BorderlessSize — DECLARES_METHOD → gui.shared.utils.graphics.BorderlessSize._replace (Runtime class dictionary)
- gui.shared.utils.graphics.BorderlessSize — DECLARES_PROPERTY → gui.shared.utils.graphics.BorderlessSize.behaviour (Runtime property descriptor)
- gui.shared.utils.graphics.BorderlessSize — DECLARES_PROPERTY → gui.shared.utils.graphics.BorderlessSize.height (Runtime property descriptor)
- gui.shared.utils.graphics.BorderlessSize — DECLARES_PROPERTY → gui.shared.utils.graphics.BorderlessSize.monitor (Runtime property descriptor)
- gui.shared.utils.graphics.BorderlessSize — DECLARES_PROPERTY → gui.shared.utils.graphics.BorderlessSize.posX (Runtime property descriptor)
- gui.shared.utils.graphics.BorderlessSize — DECLARES_PROPERTY → gui.shared.utils.graphics.BorderlessSize.posY (Runtime property descriptor)
- gui.shared.utils.graphics.BorderlessSize — DECLARES_PROPERTY → gui.shared.utils.graphics.BorderlessSize.width (Runtime property descriptor)
- gui.shared.utils.graphics.BorderlessSize — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.graphics.CONST_CONTAINER — DECLARES_METHOD → gui.shared.utils.graphics.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.utils.graphics.CONST_CONTAINER — DECLARES_METHOD → gui.shared.utils.graphics.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.utils.graphics.CONST_CONTAINER — DECLARES_METHOD → gui.shared.utils.graphics.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.utils.graphics.CONST_CONTAINER — DECLARES_METHOD → gui.shared.utils.graphics.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.utils.graphics.CONST_CONTAINER — DECLARES_METHOD → gui.shared.utils.graphics.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.utils.graphics.CONST_CONTAINER — DECLARES_METHOD → gui.shared.utils.graphics.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.utils.graphics.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.graphics.GRAPHICS_SETTINGS_STATUS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.graphics.GRAPHICS_SETTINGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.graphics.GraphicSetting — DECLARES_METHOD → gui.shared.utils.graphics.GraphicSetting._asdict (Runtime class dictionary)
- gui.shared.utils.graphics.GraphicSetting — DECLARES_METHOD → gui.shared.utils.graphics.GraphicSetting._make (Runtime class dictionary)
- gui.shared.utils.graphics.GraphicSetting — DECLARES_METHOD → gui.shared.utils.graphics.GraphicSetting._replace (Runtime class dictionary)
- gui.shared.utils.graphics.GraphicSetting — DECLARES_PROPERTY → gui.shared.utils.graphics.GraphicSetting.advanced (Runtime property descriptor)
- gui.shared.utils.graphics.GraphicSetting — DECLARES_PROPERTY → gui.shared.utils.graphics.GraphicSetting.delayed (Runtime property descriptor)
- gui.shared.utils.graphics.GraphicSetting — DECLARES_PROPERTY → gui.shared.utils.graphics.GraphicSetting.hint (Runtime property descriptor)
- gui.shared.utils.graphics.GraphicSetting — DECLARES_PROPERTY → gui.shared.utils.graphics.GraphicSetting.isArray (Runtime property descriptor)
- gui.shared.utils.graphics.GraphicSetting — DECLARES_PROPERTY → gui.shared.utils.graphics.GraphicSetting.label (Runtime property descriptor)
- gui.shared.utils.graphics.GraphicSetting — DECLARES_PROPERTY → gui.shared.utils.graphics.GraphicSetting.needRestart (Runtime property descriptor)
- gui.shared.utils.graphics.GraphicSetting — DECLARES_PROPERTY → gui.shared.utils.graphics.GraphicSetting.options (Runtime property descriptor)
- gui.shared.utils.graphics.GraphicSetting — DECLARES_PROPERTY → gui.shared.utils.graphics.GraphicSetting.value (Runtime property descriptor)
- gui.shared.utils.graphics.GraphicSetting — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.graphics.VideoMode — DECLARES_METHOD → gui.shared.utils.graphics.VideoMode._asdict (Runtime class dictionary)
- gui.shared.utils.graphics.VideoMode — DECLARES_METHOD → gui.shared.utils.graphics.VideoMode._make (Runtime class dictionary)
- gui.shared.utils.graphics.VideoMode — DECLARES_METHOD → gui.shared.utils.graphics.VideoMode._replace (Runtime class dictionary)
- gui.shared.utils.graphics.VideoMode — DECLARES_PROPERTY → gui.shared.utils.graphics.VideoMode.colorDepth (Runtime property descriptor)
- gui.shared.utils.graphics.VideoMode — DECLARES_PROPERTY → gui.shared.utils.graphics.VideoMode.height (Runtime property descriptor)
- gui.shared.utils.graphics.VideoMode — DECLARES_PROPERTY → gui.shared.utils.graphics.VideoMode.index (Runtime property descriptor)
- gui.shared.utils.graphics.VideoMode — DECLARES_PROPERTY → gui.shared.utils.graphics.VideoMode.label (Runtime property descriptor)
- gui.shared.utils.graphics.VideoMode — DECLARES_PROPERTY → gui.shared.utils.graphics.VideoMode.refreshRate (Runtime property descriptor)
- gui.shared.utils.graphics.VideoMode — DECLARES_PROPERTY → gui.shared.utils.graphics.VideoMode.width (Runtime property descriptor)
- gui.shared.utils.graphics.VideoMode — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.graphics.WindowSize — DECLARES_METHOD → gui.shared.utils.graphics.WindowSize._asdict (Runtime class dictionary)
- gui.shared.utils.graphics.WindowSize — DECLARES_METHOD → gui.shared.utils.graphics.WindowSize._make (Runtime class dictionary)
- gui.shared.utils.graphics.WindowSize — DECLARES_METHOD → gui.shared.utils.graphics.WindowSize._replace (Runtime class dictionary)
- gui.shared.utils.graphics.WindowSize — DECLARES_PROPERTY → gui.shared.utils.graphics.WindowSize.height (Runtime property descriptor)
- gui.shared.utils.graphics.WindowSize — DECLARES_PROPERTY → gui.shared.utils.graphics.WindowSize.refreshRate (Runtime property descriptor)
- gui.shared.utils.graphics.WindowSize — DECLARES_PROPERTY → gui.shared.utils.graphics.WindowSize.width (Runtime property descriptor)
- gui.shared.utils.graphics.WindowSize — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.graphics._GraphicsStatus — DECLARES_METHOD → gui.shared.utils.graphics._GraphicsStatus.isReset (Runtime class dictionary)
- gui.shared.utils.graphics._GraphicsStatus — DECLARES_METHOD → gui.shared.utils.graphics._GraphicsStatus.isShowWarning (Runtime class dictionary)
- gui.shared.utils.graphics._GraphicsStatus — DECLARES_METHOD → gui.shared.utils.graphics._GraphicsStatus.markProcessed (Runtime class dictionary)
- gui.shared.utils.graphics._GraphicsStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.graphics.range — DECLARES_METHOD → gui.shared.utils.graphics.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.utils.graphics.range — DECLARES_METHOD → gui.shared.utils.graphics.range.count (Runtime class dictionary)
- gui.shared.utils.graphics.range — DECLARES_METHOD → gui.shared.utils.graphics.range.index (Runtime class dictionary)
- gui.shared.utils.graphics.range — DECLARES_PROPERTY → gui.shared.utils.graphics.range.start (Runtime property descriptor)
- gui.shared.utils.graphics.range — DECLARES_PROPERTY → gui.shared.utils.graphics.range.step (Runtime property descriptor)
- gui.shared.utils.graphics.range — DECLARES_PROPERTY → gui.shared.utils.graphics.range.stop (Runtime property descriptor)
- gui.shared.utils.graphics.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.shared.utils.graphics — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.graphics — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:12Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 61 relationships.
