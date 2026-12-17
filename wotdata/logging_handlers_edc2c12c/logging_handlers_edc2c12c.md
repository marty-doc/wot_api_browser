# logging.handlers runtime API

- Module: logging.handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:38Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### logging.handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BaseRotatingHandler", 
    "BufferingHandler", 
    "DEFAULT_HTTP_LOGGING_PORT", 
    "DEFAULT_SOAP_LOGGING_PORT", 
    "DEFAULT_TCP_LOGGING_PORT", 
    "DEFAULT_UDP_LOGGING_PORT", 
    "DatagramHandler", 
    "HTTPHandler", 
    "MemoryHandler", 
    "NTEventLogHandler", 
    "RotatingFileHandler", 
    "SMTPHandler", 
    "ST_DEV", 
    "ST_INO", 
    "ST_MTIME", 
    "SYSLOG_TCP_PORT", 
    "SYSLOG_UDP_PORT", 
    "SocketHandler", 
    "SysLogHandler", 
    "TimedRotatingFileHandler", 
    "WatchedFileHandler", 
    "_MIDNIGHT", 
    "_unicode", 
    "cPickle", 
    "codecs", 
    "errno", 
    "logging", 
    "os", 
    "re", 
    "socket", 
    "struct", 
    "time"
  ]
}

### logging.handlers.BaseRotatingHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "emit"
  ], 
  "bases": [
    "logging.FileHandler"
  ]
}

### logging.handlers.BaseRotatingHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.BaseRotatingHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.BufferingHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "close", 
    "emit", 
    "flush", 
    "shouldFlush"
  ], 
  "bases": [
    "logging.Handler"
  ]
}

### logging.handlers.BufferingHandler.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.BufferingHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 1173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.BufferingHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.BufferingHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 1150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.BufferingHandler.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.BufferingHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 1161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.BufferingHandler.shouldFlush

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.BufferingHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 1141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.DEFAULT_HTTP_LOGGING_PORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.handlers.DEFAULT_SOAP_LOGGING_PORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.handlers.DEFAULT_TCP_LOGGING_PORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.handlers.DEFAULT_UDP_LOGGING_PORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.handlers.DatagramHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "makeSocket", 
    "send"
  ], 
  "bases": [
    "logging.handlers.SocketHandler"
  ]
}

### logging.handlers.DatagramHandler.makeSocket

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.DatagramHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.DatagramHandler.send

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.DatagramHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.HTTPHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "emit", 
    "mapLogRecord"
  ], 
  "bases": [
    "logging.Handler"
  ]
}

### logging.handlers.HTTPHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.HTTPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 1091, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.HTTPHandler.mapLogRecord

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.HTTPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.MemoryHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "close", 
    "flush", 
    "setTarget", 
    "shouldFlush"
  ], 
  "bases": [
    "logging.handlers.BufferingHandler"
  ]
}

### logging.handlers.MemoryHandler.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.MemoryHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.MemoryHandler.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.MemoryHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 1215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.MemoryHandler.setTarget

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.MemoryHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "target"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.MemoryHandler.shouldFlush

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.MemoryHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.NTEventLogHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "close", 
    "emit", 
    "getEventCategory", 
    "getEventType", 
    "getMessageID"
  ], 
  "bases": [
    "logging.Handler"
  ]
}

### logging.handlers.NTEventLogHandler.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.NTEventLogHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 1052, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.NTEventLogHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.NTEventLogHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 1033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.NTEventLogHandler.getEventCategory

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.NTEventLogHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 1011, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.NTEventLogHandler.getEventType

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.NTEventLogHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 1020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.NTEventLogHandler.getMessageID

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.NTEventLogHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 1001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.RotatingFileHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "doRollover", 
    "shouldRollover"
  ], 
  "bases": [
    "logging.handlers.BaseRotatingHandler"
  ]
}

### logging.handlers.RotatingFileHandler.doRollover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.RotatingFileHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.RotatingFileHandler.shouldRollover

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.RotatingFileHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.SMTPHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "emit", 
    "getSubject"
  ], 
  "bases": [
    "logging.Handler"
  ]
}

### logging.handlers.SMTPHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SMTPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.SMTPHandler.getSubject

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SMTPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.ST_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.handlers.ST_INO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.handlers.ST_MTIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.handlers.SYSLOG_TCP_PORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.handlers.SYSLOG_UDP_PORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.handlers.SocketHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "close", 
    "createSocket", 
    "emit", 
    "handleError", 
    "makePickle", 
    "makeSocket", 
    "send"
  ], 
  "bases": [
    "logging.Handler"
  ]
}

### logging.handlers.SocketHandler.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SocketHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.SocketHandler.createSocket

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SocketHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.SocketHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SocketHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.SocketHandler.handleError

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SocketHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.SocketHandler.makePickle

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SocketHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.SocketHandler.makeSocket

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SocketHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeout"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.SocketHandler.send

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SocketHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.SysLogHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "LOG_ALERT", 
    "LOG_AUTH", 
    "LOG_AUTHPRIV", 
    "LOG_CRIT", 
    "LOG_CRON", 
    "LOG_DAEMON", 
    "LOG_DEBUG", 
    "LOG_EMERG", 
    "LOG_ERR", 
    "LOG_FTP", 
    "LOG_INFO", 
    "LOG_KERN", 
    "LOG_LOCAL0", 
    "LOG_LOCAL1", 
    "LOG_LOCAL2", 
    "LOG_LOCAL3", 
    "LOG_LOCAL4", 
    "LOG_LOCAL5", 
    "LOG_LOCAL6", 
    "LOG_LOCAL7", 
    "LOG_LPR", 
    "LOG_MAIL", 
    "LOG_NEWS", 
    "LOG_NOTICE", 
    "LOG_SYSLOG", 
    "LOG_USER", 
    "LOG_UUCP", 
    "LOG_WARNING", 
    "_connect_unixsocket", 
    "close", 
    "emit", 
    "encodePriority", 
    "facility_names", 
    "log_format_string", 
    "mapPriority", 
    "priority_map", 
    "priority_names"
  ], 
  "bases": [
    "logging.Handler"
  ]
}

### logging.handlers.SysLogHandler._connect_unixsocket

- Kind: method
- Signature: (self, address)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SysLogHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "address"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.SysLogHandler.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SysLogHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.SysLogHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SysLogHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.SysLogHandler.encodePriority

- Kind: method
- Signature: (self, facility, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SysLogHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "facility", 
      "priority"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.SysLogHandler.mapPriority

- Kind: method
- Signature: (self, levelName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SysLogHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "levelName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.TimedRotatingFileHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "computeRollover", 
    "doRollover", 
    "getFilesToDelete", 
    "shouldRollover"
  ], 
  "bases": [
    "logging.handlers.BaseRotatingHandler"
  ]
}

### logging.handlers.TimedRotatingFileHandler.computeRollover

- Kind: method
- Signature: (self, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.TimedRotatingFileHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.TimedRotatingFileHandler.doRollover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.TimedRotatingFileHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.TimedRotatingFileHandler.getFilesToDelete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.TimedRotatingFileHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.TimedRotatingFileHandler.shouldRollover

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.TimedRotatingFileHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.WatchedFileHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_statstream", 
    "emit"
  ], 
  "bases": [
    "logging.FileHandler"
  ]
}

### logging.handlers.WatchedFileHandler._statstream

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.WatchedFileHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers.WatchedFileHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.WatchedFileHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/handlers.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### logging.handlers._MIDNIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.handlers._unicode

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- logging.handlers.BaseRotatingHandler — DECLARES_METHOD → logging.handlers.BaseRotatingHandler.emit (Runtime class dictionary)
- logging.handlers.BaseRotatingHandler — INHERITS → logging.FileHandler (Runtime class __bases__)
- logging.handlers.BufferingHandler — DECLARES_METHOD → logging.handlers.BufferingHandler.close (Runtime class dictionary)
- logging.handlers.BufferingHandler — DECLARES_METHOD → logging.handlers.BufferingHandler.emit (Runtime class dictionary)
- logging.handlers.BufferingHandler — DECLARES_METHOD → logging.handlers.BufferingHandler.flush (Runtime class dictionary)
- logging.handlers.BufferingHandler — DECLARES_METHOD → logging.handlers.BufferingHandler.shouldFlush (Runtime class dictionary)
- logging.handlers.BufferingHandler — INHERITS → logging.Handler (Runtime class __bases__)
- logging.handlers.DatagramHandler — DECLARES_METHOD → logging.handlers.DatagramHandler.makeSocket (Runtime class dictionary)
- logging.handlers.DatagramHandler — DECLARES_METHOD → logging.handlers.DatagramHandler.send (Runtime class dictionary)
- logging.handlers.DatagramHandler — INHERITS → logging.handlers.SocketHandler (Runtime class __bases__)
- logging.handlers.HTTPHandler — DECLARES_METHOD → logging.handlers.HTTPHandler.emit (Runtime class dictionary)
- logging.handlers.HTTPHandler — DECLARES_METHOD → logging.handlers.HTTPHandler.mapLogRecord (Runtime class dictionary)
- logging.handlers.HTTPHandler — INHERITS → logging.Handler (Runtime class __bases__)
- logging.handlers.MemoryHandler — DECLARES_METHOD → logging.handlers.MemoryHandler.close (Runtime class dictionary)
- logging.handlers.MemoryHandler — DECLARES_METHOD → logging.handlers.MemoryHandler.flush (Runtime class dictionary)
- logging.handlers.MemoryHandler — DECLARES_METHOD → logging.handlers.MemoryHandler.setTarget (Runtime class dictionary)
- logging.handlers.MemoryHandler — DECLARES_METHOD → logging.handlers.MemoryHandler.shouldFlush (Runtime class dictionary)
- logging.handlers.MemoryHandler — INHERITS → logging.handlers.BufferingHandler (Runtime class __bases__)
- logging.handlers.NTEventLogHandler — DECLARES_METHOD → logging.handlers.NTEventLogHandler.close (Runtime class dictionary)
- logging.handlers.NTEventLogHandler — DECLARES_METHOD → logging.handlers.NTEventLogHandler.emit (Runtime class dictionary)
- logging.handlers.NTEventLogHandler — DECLARES_METHOD → logging.handlers.NTEventLogHandler.getEventCategory (Runtime class dictionary)
- logging.handlers.NTEventLogHandler — DECLARES_METHOD → logging.handlers.NTEventLogHandler.getEventType (Runtime class dictionary)
- logging.handlers.NTEventLogHandler — DECLARES_METHOD → logging.handlers.NTEventLogHandler.getMessageID (Runtime class dictionary)
- logging.handlers.NTEventLogHandler — INHERITS → logging.Handler (Runtime class __bases__)
- logging.handlers.RotatingFileHandler — DECLARES_METHOD → logging.handlers.RotatingFileHandler.doRollover (Runtime class dictionary)
- logging.handlers.RotatingFileHandler — DECLARES_METHOD → logging.handlers.RotatingFileHandler.shouldRollover (Runtime class dictionary)
- logging.handlers.RotatingFileHandler — INHERITS → logging.handlers.BaseRotatingHandler (Runtime class __bases__)
- logging.handlers.SMTPHandler — DECLARES_METHOD → logging.handlers.SMTPHandler.emit (Runtime class dictionary)
- logging.handlers.SMTPHandler — DECLARES_METHOD → logging.handlers.SMTPHandler.getSubject (Runtime class dictionary)
- logging.handlers.SMTPHandler — INHERITS → logging.Handler (Runtime class __bases__)
- logging.handlers.SocketHandler — DECLARES_METHOD → logging.handlers.SocketHandler.close (Runtime class dictionary)
- logging.handlers.SocketHandler — DECLARES_METHOD → logging.handlers.SocketHandler.createSocket (Runtime class dictionary)
- logging.handlers.SocketHandler — DECLARES_METHOD → logging.handlers.SocketHandler.emit (Runtime class dictionary)
- logging.handlers.SocketHandler — DECLARES_METHOD → logging.handlers.SocketHandler.handleError (Runtime class dictionary)
- logging.handlers.SocketHandler — DECLARES_METHOD → logging.handlers.SocketHandler.makePickle (Runtime class dictionary)
- logging.handlers.SocketHandler — DECLARES_METHOD → logging.handlers.SocketHandler.makeSocket (Runtime class dictionary)
- logging.handlers.SocketHandler — DECLARES_METHOD → logging.handlers.SocketHandler.send (Runtime class dictionary)
- logging.handlers.SocketHandler — INHERITS → logging.Handler (Runtime class __bases__)
- logging.handlers.SysLogHandler — DECLARES_METHOD → logging.handlers.SysLogHandler._connect_unixsocket (Runtime class dictionary)
- logging.handlers.SysLogHandler — DECLARES_METHOD → logging.handlers.SysLogHandler.close (Runtime class dictionary)
- logging.handlers.SysLogHandler — DECLARES_METHOD → logging.handlers.SysLogHandler.emit (Runtime class dictionary)
- logging.handlers.SysLogHandler — DECLARES_METHOD → logging.handlers.SysLogHandler.encodePriority (Runtime class dictionary)
- logging.handlers.SysLogHandler — DECLARES_METHOD → logging.handlers.SysLogHandler.mapPriority (Runtime class dictionary)
- logging.handlers.SysLogHandler — INHERITS → logging.Handler (Runtime class __bases__)
- logging.handlers.TimedRotatingFileHandler — DECLARES_METHOD → logging.handlers.TimedRotatingFileHandler.computeRollover (Runtime class dictionary)
- logging.handlers.TimedRotatingFileHandler — DECLARES_METHOD → logging.handlers.TimedRotatingFileHandler.doRollover (Runtime class dictionary)
- logging.handlers.TimedRotatingFileHandler — DECLARES_METHOD → logging.handlers.TimedRotatingFileHandler.getFilesToDelete (Runtime class dictionary)
- logging.handlers.TimedRotatingFileHandler — DECLARES_METHOD → logging.handlers.TimedRotatingFileHandler.shouldRollover (Runtime class dictionary)
- logging.handlers.TimedRotatingFileHandler — INHERITS → logging.handlers.BaseRotatingHandler (Runtime class __bases__)
- logging.handlers.WatchedFileHandler — DECLARES_METHOD → logging.handlers.WatchedFileHandler._statstream (Runtime class dictionary)
- logging.handlers.WatchedFileHandler — DECLARES_METHOD → logging.handlers.WatchedFileHandler.emit (Runtime class dictionary)
- logging.handlers.WatchedFileHandler — INHERITS → logging.FileHandler (Runtime class __bases__)
- logging.handlers — IMPORTS → cPickle (Runtime module namespace reference)
- logging.handlers — IMPORTS → codecs (Runtime module namespace reference)
- logging.handlers — IMPORTS → errno (Runtime module namespace reference)
- logging.handlers — IMPORTS → logging (Runtime module namespace reference)
- logging.handlers — IMPORTS → os (Runtime module namespace reference)
- logging.handlers — IMPORTS → re (Runtime module namespace reference)
- logging.handlers — IMPORTS → socket (Runtime module namespace reference)
- logging.handlers — IMPORTS → struct (Runtime module namespace reference)
- logging.handlers — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:38Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 61 relationships.
