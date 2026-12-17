# messenger.formatters runtime API

- Module: messenger.formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:01Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### messenger.formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "NCContextItemFormatter", 
    "NC_CONTEXT_ITEM_TYPE", 
    "SysMsgExtraData", 
    "TimeFormatter", 
    "_SMILEY_BREAK", 
    "_SMILEY_TRIGGERS_RE", 
    "_logger", 
    "absolute_import", 
    "auto_boxes_subformatters", 
    "backport", 
    "chat_message", 
    "collections_by_type", 
    "escapeSmileys", 
    "g_settings", 
    "getTime", 
    "gmtime", 
    "logging", 
    "namedtuple", 
    "personal_missions_formatters", 
    "personal_reserves", 
    "re", 
    "service_channel", 
    "service_channel_helpers", 
    "time_utils", 
    "token_quest_subformatters", 
    "unicode", 
    "users_messages", 
    "wot_plus"
  ]
}

### messenger.formatters.NCContextItemFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_formats", 
    "_makeLocalTimeString", 
    "getDateTimeFormat", 
    "getFractionalFormat", 
    "getGoldFormat", 
    "getIntegralFormat", 
    "getItemFormat", 
    "getLongDateFormat", 
    "getLongTimeFormat", 
    "getNiceNumberFormat", 
    "getShortDateFormat", 
    "getShortTimeFormat", 
    "getStringFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.NCContextItemFormatter._makeLocalTimeString

- Kind: method
- Signature: (cls, value, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.NCContextItemFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "value", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.NCContextItemFormatter.getDateTimeFormat

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.NCContextItemFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.NCContextItemFormatter.getFractionalFormat

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.NCContextItemFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.NCContextItemFormatter.getGoldFormat

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.NCContextItemFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.NCContextItemFormatter.getIntegralFormat

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.NCContextItemFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.NCContextItemFormatter.getItemFormat

- Kind: method
- Signature: (cls, itemType, itemValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.NCContextItemFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "itemType", 
      "itemValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.NCContextItemFormatter.getLongDateFormat

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.NCContextItemFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.NCContextItemFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.NCContextItemFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.NCContextItemFormatter.getNiceNumberFormat

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.NCContextItemFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.NCContextItemFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.NCContextItemFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.NCContextItemFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.NCContextItemFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.NCContextItemFormatter.getStringFormat

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.NCContextItemFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.NC_CONTEXT_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DATETIME", 
    "FRACTIONAL", 
    "GOLD", 
    "INTEGRAL", 
    "LONG_DATE", 
    "LONG_TIME", 
    "NICE_NUMBER", 
    "SHORT_DATE", 
    "SHORT_TIME", 
    "STRING"
  ], 
  "bases": []
}

### messenger.formatters.SysMsgExtraData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SysMsgExtraData(type, data)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.formatters.SysMsgExtraData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.SysMsgExtraData", 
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

### messenger.formatters.SysMsgExtraData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SysMsgExtraData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.formatters.SysMsgExtraData", 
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

### messenger.formatters.SysMsgExtraData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SysMsgExtraData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.formatters.SysMsgExtraData", 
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

### messenger.formatters.SysMsgExtraData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.SysMsgExtraData"
}

### messenger.formatters.SysMsgExtraData.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.SysMsgExtraData"
}

### messenger.formatters.TimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### messenger.formatters.escapeSmileys

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.getTime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "time() -> floating point number\n\nReturn the current time in seconds since the Epoch.\nFractions of a second may be present if the system clock provides them.", 
    "kind": "native_callable"
  }
}

### messenger.formatters.gmtime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

gmtime([seconds]) -> (tm_year, tm_mon, tm_mday, tm_hour, tm_min,
                       tm_sec, tm_wday, tm_yday, tm_isdst)

Convert seconds since the Epoch to a time tuple expressing UTC (a.k.a.
GMT).  When 'seconds' is not passed in, convert the current time instead.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "gmtime([seconds]) -> (tm_year, tm_mon, tm_mday, tm_hour, tm_min,\n                       tm_sec, tm_wday, tm_yday, tm_isdst)\n\nConvert seconds since the Epoch to a time tuple expressing UTC (a.k.a.\nGMT).  When 'seconds' is not passed in, convert the current time instead.", 
    "kind": "native_callable"
  }
}

### messenger.formatters.namedtuple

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

### messenger.formatters.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.formatters.NCContextItemFormatter — DECLARES_METHOD → messenger.formatters.NCContextItemFormatter._makeLocalTimeString (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter — DECLARES_METHOD → messenger.formatters.NCContextItemFormatter.getDateTimeFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter — DECLARES_METHOD → messenger.formatters.NCContextItemFormatter.getFractionalFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter — DECLARES_METHOD → messenger.formatters.NCContextItemFormatter.getGoldFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter — DECLARES_METHOD → messenger.formatters.NCContextItemFormatter.getIntegralFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter — DECLARES_METHOD → messenger.formatters.NCContextItemFormatter.getItemFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter — DECLARES_METHOD → messenger.formatters.NCContextItemFormatter.getLongDateFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter — DECLARES_METHOD → messenger.formatters.NCContextItemFormatter.getLongTimeFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter — DECLARES_METHOD → messenger.formatters.NCContextItemFormatter.getNiceNumberFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter — DECLARES_METHOD → messenger.formatters.NCContextItemFormatter.getShortDateFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter — DECLARES_METHOD → messenger.formatters.NCContextItemFormatter.getShortTimeFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter — DECLARES_METHOD → messenger.formatters.NCContextItemFormatter.getStringFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.SysMsgExtraData — DECLARES_METHOD → messenger.formatters.SysMsgExtraData._asdict (Runtime class dictionary)
- messenger.formatters.SysMsgExtraData — DECLARES_METHOD → messenger.formatters.SysMsgExtraData._make (Runtime class dictionary)
- messenger.formatters.SysMsgExtraData — DECLARES_METHOD → messenger.formatters.SysMsgExtraData._replace (Runtime class dictionary)
- messenger.formatters.SysMsgExtraData — DECLARES_PROPERTY → messenger.formatters.SysMsgExtraData.data (Runtime property descriptor)
- messenger.formatters.SysMsgExtraData — DECLARES_PROPERTY → messenger.formatters.SysMsgExtraData.type (Runtime property descriptor)
- messenger.formatters.SysMsgExtraData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.formatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- messenger.formatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- messenger.formatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- messenger.formatters — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- messenger.formatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- messenger.formatters — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- messenger.formatters — IMPORTS → logging (Runtime module namespace reference)
- messenger.formatters — IMPORTS → messenger.formatters.auto_boxes_subformatters (Runtime module namespace reference)
- messenger.formatters — IMPORTS → messenger.formatters.chat_message (Runtime module namespace reference)
- messenger.formatters — IMPORTS → messenger.formatters.collections_by_type (Runtime module namespace reference)
- messenger.formatters — IMPORTS → messenger.formatters.personal_missions_formatters (Runtime module namespace reference)
- messenger.formatters — IMPORTS → messenger.formatters.personal_reserves (Runtime module namespace reference)
- messenger.formatters — IMPORTS → messenger.formatters.service_channel (Runtime module namespace reference)
- messenger.formatters — IMPORTS → messenger.formatters.service_channel_helpers (Runtime module namespace reference)
- messenger.formatters — IMPORTS → messenger.formatters.token_quest_subformatters (Runtime module namespace reference)
- messenger.formatters — IMPORTS → messenger.formatters.users_messages (Runtime module namespace reference)
- messenger.formatters — IMPORTS → messenger.formatters.wot_plus (Runtime module namespace reference)
- messenger.formatters — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:01Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 48 relationships.
