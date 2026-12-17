# gui.Scaleform.managers.windows_stored_data runtime API

- Module: gui.Scaleform.managers.windows_stored_data
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:35Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### gui.Scaleform.managers.windows_stored_data

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "CarouselWindowStoredData", 
    "ChannelWindowStoredData", 
    "DATA_TYPE", 
    "DEF_TARGET_MASK", 
    "STORED_DATA_MAX_LENGTH", 
    "STORED_DATA_REV", 
    "SoftException", 
    "TARGET_ID", 
    "UniqueWindowStoredData", 
    "WindowGeometry", 
    "WindowStoredData", 
    "WindowViewMeta", 
    "WindowsStoredDataLoader", 
    "_WindowsStoredDataManager", 
    "_logger", 
    "_populateStoredData", 
    "_updateStoredData", 
    "absolute_import", 
    "basestring", 
    "defaultdict", 
    "functools", 
    "g_windowsStoredData", 
    "isClientIDValid", 
    "logging", 
    "namedtuple", 
    "round_py2_style_int", 
    "stored_window", 
    "viewitems"
  ]
}

### gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_clientID", 
    "getDataType", 
    "getFindCriteria", 
    "isRequiredWindow", 
    "make", 
    "pack"
  ], 
  "bases": [
    "gui.Scaleform.managers.windows_stored_data.WindowStoredData"
  ]
}

### gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.getDataType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.getFindCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.isRequiredWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.make

- Kind: method
- Signature: (cls, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_channelID", 
    "_protoType", 
    "getDataType", 
    "getFindCriteria", 
    "isRequiredWindow", 
    "make", 
    "pack"
  ], 
  "bases": [
    "gui.Scaleform.managers.windows_stored_data.WindowStoredData"
  ]
}

### gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.getDataType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.getFindCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.isRequiredWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.make

- Kind: method
- Signature: (cls, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.DATA_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CAROUSEL_WINDOW", 
    "CHANNEL_WINDOW", 
    "RANGE", 
    "UNIQUE_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.windows_stored_data.DEF_TARGET_MASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.managers.windows_stored_data.STORED_DATA_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.managers.windows_stored_data.STORED_DATA_REV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.managers.windows_stored_data.SoftException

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

### gui.Scaleform.managers.windows_stored_data.TARGET_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "CHANNEL_CAROUSEL", 
    "CHAT_MANAGEMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_uniqueName", 
    "getDataType", 
    "getFindCriteria", 
    "isRequiredWindow", 
    "make", 
    "pack"
  ], 
  "bases": [
    "gui.Scaleform.managers.windows_stored_data.WindowStoredData"
  ]
}

### gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.getDataType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.getFindCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.isRequiredWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.make

- Kind: method
- Signature: (cls, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.WindowGeometry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

WindowGeometry(x, y, width, height)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "height", 
    "width", 
    "x", 
    "y"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.managers.windows_stored_data.WindowGeometry._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowGeometry", 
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

### gui.Scaleform.managers.windows_stored_data.WindowGeometry._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new WindowGeometry object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowGeometry", 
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

### gui.Scaleform.managers.windows_stored_data.WindowGeometry._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new WindowGeometry object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowGeometry", 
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

### gui.Scaleform.managers.windows_stored_data.WindowGeometry.height

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowGeometry"
}

### gui.Scaleform.managers.windows_stored_data.WindowGeometry.width

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowGeometry"
}

### gui.Scaleform.managers.windows_stored_data.WindowGeometry.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowGeometry"
}

### gui.Scaleform.managers.windows_stored_data.WindowGeometry.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowGeometry"
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_geometry", 
    "_trusted", 
    "getDataType", 
    "getFindCriteria", 
    "getGeometry", 
    "isRequiredWindow", 
    "isTrusted", 
    "make", 
    "pack", 
    "setGeometry", 
    "setTrusted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.getDataType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.getFindCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.getGeometry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.isRequiredWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.isTrusted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.make

- Kind: method
- Signature: (cls, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.setGeometry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.setTrusted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.WindowViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_getGeometryS", 
    "as_setGeometryS", 
    "onSourceLoaded", 
    "onTryClosing", 
    "onWindowMinimize"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta"
  ]
}

### gui.Scaleform.managers.windows_stored_data.WindowViewMeta.as_getGeometryS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WindowViewMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.WindowViewMeta.as_setGeometryS

- Kind: method
- Signature: (self, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowViewMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "width", 
      "height"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WindowViewMeta.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.WindowViewMeta.onSourceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WindowViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.WindowViewMeta.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WindowViewMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.WindowViewMeta.onWindowMinimize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WindowViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "flush", 
    "load"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader.flush

- Kind: method
- Signature: (self, mask, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mask", 
      "records"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/WindowsStoredDataLoader.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/WindowsStoredDataLoader.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addData", 
    "addTarget", 
    "getData", 
    "getMap", 
    "isTargetEnabled", 
    "removeTarget", 
    "setTrustedCriteria", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.addData

- Kind: method
- Signature: (self, targetID, dataType, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "targetID", 
      "dataType", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.addTarget

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.getData

- Kind: method
- Signature: (self, targetID, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.getMap

- Kind: method
- Signature: (self, targetID, dataType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "dataType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.isTargetEnabled

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.removeTarget

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.setTrustedCriteria

- Kind: method
- Signature: (self, targetID, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.managers.windows_stored_data._populateStoredData

- Kind: function
- Signature: (targetID, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "targetID", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data._updateStoredData

- Kind: function
- Signature: (targetID, dataType, pyWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "targetID", 
      "dataType", 
      "pyWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.windows_stored_data.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.managers.windows_stored_data.g_windowsStoredData

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_WindowsStoredDataManager__targetMask", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_WindowsStoredDataManager__isStarted", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_WindowsStoredDataManager__storedData", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_WindowsStoredDataManager__supported", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_WindowsStoredDataManager__trustedCriteria", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_WindowsStoredDataManager__loader", 
      "type": "gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader"
    }
  ], 
  "class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### gui.Scaleform.managers.windows_stored_data.isClientIDValid

- Kind: function
- Signature: (clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/channel_num_gen.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.namedtuple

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

### gui.Scaleform.managers.windows_stored_data.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.windows_stored_data.stored_window

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.windows_stored_data.viewitems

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

- gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.getDataType (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.getFindCriteria (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.isRequiredWindow (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.make (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.pack (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData — INHERITS → gui.Scaleform.managers.windows_stored_data.WindowStoredData (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.getDataType (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.getFindCriteria (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.isRequiredWindow (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.make (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.pack (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData — INHERITS → gui.Scaleform.managers.windows_stored_data.WindowStoredData (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.DATA_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.TARGET_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.getDataType (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.getFindCriteria (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.isRequiredWindow (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.make (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.pack (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData — INHERITS → gui.Scaleform.managers.windows_stored_data.WindowStoredData (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.WindowGeometry — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowGeometry._asdict (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowGeometry — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowGeometry._make (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowGeometry — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowGeometry._replace (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowGeometry — DECLARES_PROPERTY → gui.Scaleform.managers.windows_stored_data.WindowGeometry.height (Runtime property descriptor)
- gui.Scaleform.managers.windows_stored_data.WindowGeometry — DECLARES_PROPERTY → gui.Scaleform.managers.windows_stored_data.WindowGeometry.width (Runtime property descriptor)
- gui.Scaleform.managers.windows_stored_data.WindowGeometry — DECLARES_PROPERTY → gui.Scaleform.managers.windows_stored_data.WindowGeometry.x (Runtime property descriptor)
- gui.Scaleform.managers.windows_stored_data.WindowGeometry — DECLARES_PROPERTY → gui.Scaleform.managers.windows_stored_data.WindowGeometry.y (Runtime property descriptor)
- gui.Scaleform.managers.windows_stored_data.WindowGeometry — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowStoredData.getDataType (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowStoredData.getFindCriteria (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowStoredData.getGeometry (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowStoredData.isRequiredWindow (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowStoredData.isTrusted (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowStoredData.make (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowStoredData.pack (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowStoredData.setGeometry (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowStoredData.setTrusted (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.WindowViewMeta — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowViewMeta.as_getGeometryS (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowViewMeta — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowViewMeta.as_setGeometryS (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowViewMeta — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowViewMeta.onSourceLoaded (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowViewMeta — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowViewMeta.onTryClosing (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowViewMeta — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowViewMeta.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowViewMeta — INHERITS → gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader.flush (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader.load (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.addData (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.addTarget (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.getData (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.getMap (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.isTargetEnabled (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.removeTarget (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.setTrustedCriteria (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.start (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager — DECLARES_METHOD → gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.stop (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.stored_window — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.managers.windows_stored_data — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager (Instance found in module global namespace)
- gui.Scaleform.managers.windows_stored_data — IMPORTS → functools (Runtime module namespace reference)
- gui.Scaleform.managers.windows_stored_data — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:35Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 65 relationships.
