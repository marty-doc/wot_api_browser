# gui.shared.utils.monitor_settings runtime API

- Module: gui.shared.utils.monitor_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:19Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### gui.shared.utils.monitor_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "BorderlessSize", 
    "GUI", 
    "MonitorSettings", 
    "VideoMode", 
    "WindowSize", 
    "absolute_import", 
    "findFirst", 
    "g_monitorSettings", 
    "getSuitableVideoModes", 
    "getSuitableWindowSizes", 
    "lmap", 
    "math"
  ]
}

### gui.shared.utils.monitor_settings.BorderlessSize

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

### gui.shared.utils.monitor_settings.BorderlessSize._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize", 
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

### gui.shared.utils.monitor_settings.BorderlessSize._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BorderlessSize object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize", 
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

### gui.shared.utils.monitor_settings.BorderlessSize._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BorderlessSize object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize", 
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

### gui.shared.utils.monitor_settings.BorderlessSize.behaviour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize"
}

### gui.shared.utils.monitor_settings.BorderlessSize.height

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize"
}

### gui.shared.utils.monitor_settings.BorderlessSize.monitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize"
}

### gui.shared.utils.monitor_settings.BorderlessSize.posX

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize"
}

### gui.shared.utils.monitor_settings.BorderlessSize.posY

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize"
}

### gui.shared.utils.monitor_settings.BorderlessSize.width

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize"
}

### gui.shared.utils.monitor_settings.MonitorSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "activeMonitor", 
    "borderlessSizes", 
    "changeBorderlessSize", 
    "changeMonitor", 
    "changeWindowSize", 
    "currentBorderlessSize", 
    "currentMonitor", 
    "currentVideoMode", 
    "currentWindowSize", 
    "isBorderless", 
    "isFullscreen", 
    "isMonitorChanged", 
    "isWindowed", 
    "maxParams", 
    "noRestartExclusiveFullscreenMonitorIndex", 
    "screenResolution", 
    "setBorderless", 
    "setGlyphCache", 
    "setWindowed", 
    "videoModes", 
    "videoModesForAdapterOutputIndex", 
    "windowMode", 
    "windowSizes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.monitor_settings.MonitorSettings.activeMonitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

### gui.shared.utils.monitor_settings.MonitorSettings.borderlessSizes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

### gui.shared.utils.monitor_settings.MonitorSettings.changeBorderlessSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/monitor_settings.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.monitor_settings.MonitorSettings.changeMonitor

- Kind: method
- Signature: (self, monitorIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "monitorIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/monitor_settings.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.monitor_settings.MonitorSettings.changeWindowSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/monitor_settings.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.monitor_settings.MonitorSettings.currentBorderlessSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

### gui.shared.utils.monitor_settings.MonitorSettings.currentMonitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

### gui.shared.utils.monitor_settings.MonitorSettings.currentVideoMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

### gui.shared.utils.monitor_settings.MonitorSettings.currentWindowSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

### gui.shared.utils.monitor_settings.MonitorSettings.isBorderless

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/monitor_settings.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.monitor_settings.MonitorSettings.isFullscreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/monitor_settings.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.monitor_settings.MonitorSettings.isMonitorChanged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

### gui.shared.utils.monitor_settings.MonitorSettings.isWindowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/monitor_settings.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.monitor_settings.MonitorSettings.maxParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/monitor_settings.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.monitor_settings.MonitorSettings.noRestartExclusiveFullscreenMonitorIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

### gui.shared.utils.monitor_settings.MonitorSettings.screenResolution

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

### gui.shared.utils.monitor_settings.MonitorSettings.setBorderless

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/monitor_settings.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.monitor_settings.MonitorSettings.setGlyphCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/shared/utils/monitor_settings.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.monitor_settings.MonitorSettings.setWindowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/monitor_settings.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.monitor_settings.MonitorSettings.videoModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

### gui.shared.utils.monitor_settings.MonitorSettings.videoModesForAdapterOutputIndex

- Kind: method
- Signature: (self, adapterOutputIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "adapterOutputIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/monitor_settings.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.monitor_settings.MonitorSettings.windowMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

### gui.shared.utils.monitor_settings.MonitorSettings.windowSizes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

### gui.shared.utils.monitor_settings.VideoMode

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

### gui.shared.utils.monitor_settings.VideoMode._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode", 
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

### gui.shared.utils.monitor_settings.VideoMode._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VideoMode object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode", 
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

### gui.shared.utils.monitor_settings.VideoMode._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VideoMode object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode", 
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

### gui.shared.utils.monitor_settings.VideoMode.colorDepth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode"
}

### gui.shared.utils.monitor_settings.VideoMode.height

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode"
}

### gui.shared.utils.monitor_settings.VideoMode.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode"
}

### gui.shared.utils.monitor_settings.VideoMode.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode"
}

### gui.shared.utils.monitor_settings.VideoMode.refreshRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode"
}

### gui.shared.utils.monitor_settings.VideoMode.width

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode"
}

### gui.shared.utils.monitor_settings.WindowSize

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

### gui.shared.utils.monitor_settings.WindowSize._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.WindowSize", 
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

### gui.shared.utils.monitor_settings.WindowSize._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new WindowSize object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.WindowSize", 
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

### gui.shared.utils.monitor_settings.WindowSize._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new WindowSize object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.monitor_settings.WindowSize", 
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

### gui.shared.utils.monitor_settings.WindowSize.height

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.WindowSize"
}

### gui.shared.utils.monitor_settings.WindowSize.refreshRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.WindowSize"
}

### gui.shared.utils.monitor_settings.WindowSize.width

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.WindowSize"
}

### gui.shared.utils.monitor_settings.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.monitor_settings.g_monitorSettings

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "_MonitorSettings__monitorChanged", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_MonitorSettings__suitableVideoModes", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_MonitorSettings__suitableWindowSizes", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_MonitorSettings__currentMonitorIdx", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

### gui.shared.utils.monitor_settings.getSuitableVideoModes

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

### gui.shared.utils.monitor_settings.getSuitableWindowSizes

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

### gui.shared.utils.monitor_settings.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.monitor_settings.BorderlessSize — DECLARES_METHOD → gui.shared.utils.monitor_settings.BorderlessSize._asdict (Runtime class dictionary)
- gui.shared.utils.monitor_settings.BorderlessSize — DECLARES_METHOD → gui.shared.utils.monitor_settings.BorderlessSize._make (Runtime class dictionary)
- gui.shared.utils.monitor_settings.BorderlessSize — DECLARES_METHOD → gui.shared.utils.monitor_settings.BorderlessSize._replace (Runtime class dictionary)
- gui.shared.utils.monitor_settings.BorderlessSize — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.BorderlessSize.behaviour (Runtime property descriptor)
- gui.shared.utils.monitor_settings.BorderlessSize — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.BorderlessSize.height (Runtime property descriptor)
- gui.shared.utils.monitor_settings.BorderlessSize — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.BorderlessSize.monitor (Runtime property descriptor)
- gui.shared.utils.monitor_settings.BorderlessSize — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.BorderlessSize.posX (Runtime property descriptor)
- gui.shared.utils.monitor_settings.BorderlessSize — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.BorderlessSize.posY (Runtime property descriptor)
- gui.shared.utils.monitor_settings.BorderlessSize — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.BorderlessSize.width (Runtime property descriptor)
- gui.shared.utils.monitor_settings.BorderlessSize — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_METHOD → gui.shared.utils.monitor_settings.MonitorSettings.changeBorderlessSize (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_METHOD → gui.shared.utils.monitor_settings.MonitorSettings.changeMonitor (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_METHOD → gui.shared.utils.monitor_settings.MonitorSettings.changeWindowSize (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_METHOD → gui.shared.utils.monitor_settings.MonitorSettings.isBorderless (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_METHOD → gui.shared.utils.monitor_settings.MonitorSettings.isFullscreen (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_METHOD → gui.shared.utils.monitor_settings.MonitorSettings.isWindowed (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_METHOD → gui.shared.utils.monitor_settings.MonitorSettings.maxParams (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_METHOD → gui.shared.utils.monitor_settings.MonitorSettings.setBorderless (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_METHOD → gui.shared.utils.monitor_settings.MonitorSettings.setGlyphCache (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_METHOD → gui.shared.utils.monitor_settings.MonitorSettings.setWindowed (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_METHOD → gui.shared.utils.monitor_settings.MonitorSettings.videoModesForAdapterOutputIndex (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.MonitorSettings.activeMonitor (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.MonitorSettings.borderlessSizes (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.MonitorSettings.currentBorderlessSize (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.MonitorSettings.currentMonitor (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.MonitorSettings.currentVideoMode (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.MonitorSettings.currentWindowSize (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.MonitorSettings.isMonitorChanged (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.MonitorSettings.noRestartExclusiveFullscreenMonitorIndex (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.MonitorSettings.screenResolution (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.MonitorSettings.videoModes (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.MonitorSettings.windowMode (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.MonitorSettings.windowSizes (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.monitor_settings.VideoMode — DECLARES_METHOD → gui.shared.utils.monitor_settings.VideoMode._asdict (Runtime class dictionary)
- gui.shared.utils.monitor_settings.VideoMode — DECLARES_METHOD → gui.shared.utils.monitor_settings.VideoMode._make (Runtime class dictionary)
- gui.shared.utils.monitor_settings.VideoMode — DECLARES_METHOD → gui.shared.utils.monitor_settings.VideoMode._replace (Runtime class dictionary)
- gui.shared.utils.monitor_settings.VideoMode — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.VideoMode.colorDepth (Runtime property descriptor)
- gui.shared.utils.monitor_settings.VideoMode — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.VideoMode.height (Runtime property descriptor)
- gui.shared.utils.monitor_settings.VideoMode — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.VideoMode.index (Runtime property descriptor)
- gui.shared.utils.monitor_settings.VideoMode — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.VideoMode.label (Runtime property descriptor)
- gui.shared.utils.monitor_settings.VideoMode — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.VideoMode.refreshRate (Runtime property descriptor)
- gui.shared.utils.monitor_settings.VideoMode — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.VideoMode.width (Runtime property descriptor)
- gui.shared.utils.monitor_settings.VideoMode — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.monitor_settings.WindowSize — DECLARES_METHOD → gui.shared.utils.monitor_settings.WindowSize._asdict (Runtime class dictionary)
- gui.shared.utils.monitor_settings.WindowSize — DECLARES_METHOD → gui.shared.utils.monitor_settings.WindowSize._make (Runtime class dictionary)
- gui.shared.utils.monitor_settings.WindowSize — DECLARES_METHOD → gui.shared.utils.monitor_settings.WindowSize._replace (Runtime class dictionary)
- gui.shared.utils.monitor_settings.WindowSize — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.WindowSize.height (Runtime property descriptor)
- gui.shared.utils.monitor_settings.WindowSize — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.WindowSize.refreshRate (Runtime property descriptor)
- gui.shared.utils.monitor_settings.WindowSize — DECLARES_PROPERTY → gui.shared.utils.monitor_settings.WindowSize.width (Runtime property descriptor)
- gui.shared.utils.monitor_settings.WindowSize — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.monitor_settings — EXPOSES_RUNTIME_INSTANCE → gui.shared.utils.monitor_settings.MonitorSettings (Instance found in module global namespace)
- gui.shared.utils.monitor_settings — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.monitor_settings — IMPORTS → GUI (Runtime module namespace reference)
- gui.shared.utils.monitor_settings — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:19Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 55 relationships.
