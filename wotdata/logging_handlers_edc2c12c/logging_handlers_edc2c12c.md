# logging.handlers runtime API

- Module: logging.handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:48Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### logging.handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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
  "attribute_count": 4, 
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
  "owner_class": "logging.handlers.BaseRotatingHandler"
}

### logging.handlers.BufferingHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "logging.handlers.BufferingHandler"
}

### logging.handlers.BufferingHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.BufferingHandler"
}

### logging.handlers.BufferingHandler.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.BufferingHandler"
}

### logging.handlers.BufferingHandler.shouldFlush

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.BufferingHandler"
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
  "attribute_count": 5, 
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
  "owner_class": "logging.handlers.DatagramHandler"
}

### logging.handlers.DatagramHandler.send

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.DatagramHandler"
}

### logging.handlers.HTTPHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "logging.handlers.HTTPHandler"
}

### logging.handlers.HTTPHandler.mapLogRecord

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.HTTPHandler"
}

### logging.handlers.MemoryHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "logging.handlers.MemoryHandler"
}

### logging.handlers.MemoryHandler.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.MemoryHandler"
}

### logging.handlers.MemoryHandler.setTarget

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.MemoryHandler"
}

### logging.handlers.MemoryHandler.shouldFlush

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.MemoryHandler"
}

### logging.handlers.NTEventLogHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "logging.handlers.NTEventLogHandler"
}

### logging.handlers.NTEventLogHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.NTEventLogHandler"
}

### logging.handlers.NTEventLogHandler.getEventCategory

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.NTEventLogHandler"
}

### logging.handlers.NTEventLogHandler.getEventType

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.NTEventLogHandler"
}

### logging.handlers.NTEventLogHandler.getMessageID

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.NTEventLogHandler"
}

### logging.handlers.RotatingFileHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "logging.handlers.RotatingFileHandler"
}

### logging.handlers.RotatingFileHandler.shouldRollover

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.RotatingFileHandler"
}

### logging.handlers.SMTPHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "logging.handlers.SMTPHandler"
}

### logging.handlers.SMTPHandler.getSubject

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SMTPHandler"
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
  "attribute_count": 10, 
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
  "owner_class": "logging.handlers.SocketHandler"
}

### logging.handlers.SocketHandler.createSocket

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SocketHandler"
}

### logging.handlers.SocketHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SocketHandler"
}

### logging.handlers.SocketHandler.handleError

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SocketHandler"
}

### logging.handlers.SocketHandler.makePickle

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SocketHandler"
}

### logging.handlers.SocketHandler.makeSocket

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SocketHandler"
}

### logging.handlers.SocketHandler.send

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SocketHandler"
}

### logging.handlers.SysLogHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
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
  "owner_class": "logging.handlers.SysLogHandler"
}

### logging.handlers.SysLogHandler.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SysLogHandler"
}

### logging.handlers.SysLogHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SysLogHandler"
}

### logging.handlers.SysLogHandler.encodePriority

- Kind: method
- Signature: (self, facility, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SysLogHandler"
}

### logging.handlers.SysLogHandler.mapPriority

- Kind: method
- Signature: (self, levelName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.SysLogHandler"
}

### logging.handlers.TimedRotatingFileHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "logging.handlers.TimedRotatingFileHandler"
}

### logging.handlers.TimedRotatingFileHandler.doRollover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.TimedRotatingFileHandler"
}

### logging.handlers.TimedRotatingFileHandler.getFilesToDelete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.TimedRotatingFileHandler"
}

### logging.handlers.TimedRotatingFileHandler.shouldRollover

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.TimedRotatingFileHandler"
}

### logging.handlers.WatchedFileHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "logging.handlers.WatchedFileHandler"
}

### logging.handlers.WatchedFileHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.handlers.WatchedFileHandler"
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

- 2026-12-13T12:33:48Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 61 relationships.
