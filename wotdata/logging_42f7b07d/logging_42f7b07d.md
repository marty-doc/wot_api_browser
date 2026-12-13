# logging runtime API

- Module: logging
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:23Z
- Symbols: 134
- Resources: 0

## Runtime symbols

### logging

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 90, 
  "attribute_names": [
    "BASIC_FORMAT", 
    "BufferingFormatter", 
    "CRITICAL", 
    "DEBUG", 
    "ERROR", 
    "FATAL", 
    "FileHandler", 
    "Filter", 
    "Filterer", 
    "Formatter", 
    "Handler", 
    "INFO", 
    "LogRecord", 
    "Logger", 
    "LoggerAdapter", 
    "Manager", 
    "NOTSET", 
    "NullHandler", 
    "PlaceHolder", 
    "RootLogger", 
    "StreamHandler", 
    "WARN", 
    "WARNING", 
    "_acquireLock", 
    "_addHandlerRef", 
    "_checkLevel", 
    "_defaultFormatter", 
    "_handlerList", 
    "_handlers", 
    "_levelNames", 
    "_lock", 
    "_loggerClass", 
    "_releaseLock", 
    "_removeHandlerRef", 
    "_showwarning", 
    "_srcfile", 
    "_startTime", 
    "_unicode", 
    "_warnings_showwarning", 
    "addLevelName", 
    "atexit", 
    "basicConfig", 
    "cStringIO", 
    "captureWarnings", 
    "codecs", 
    "collections", 
    "config", 
    "critical", 
    "currentframe", 
    "debug", 
    "disable", 
    "error", 
    "exception", 
    "fatal", 
    "getLevelName", 
    "getLogger", 
    "getLoggerClass", 
    "handlers", 
    "info", 
    "log", 
    "logMultiprocessing", 
    "logProcesses", 
    "logThreads", 
    "makeLogRecord", 
    "os", 
    "raiseExceptions", 
    "root", 
    "setLoggerClass", 
    "shutdown", 
    "sys", 
    "thread", 
    "threading", 
    "time", 
    "traceback", 
    "warn", 
    "warning", 
    "warnings", 
    "weakref"
  ]
}

### logging.BASIC_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### logging.BufferingFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "format", 
    "formatFooter", 
    "formatHeader"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### logging.BufferingFormatter.format

- Kind: method
- Signature: (self, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.BufferingFormatter"
}

### logging.BufferingFormatter.formatFooter

- Kind: method
- Signature: (self, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.BufferingFormatter"
}

### logging.BufferingFormatter.formatHeader

- Kind: method
- Signature: (self, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.BufferingFormatter"
}

### logging.CRITICAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.DEBUG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.ERROR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.FATAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.FileHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_open", 
    "close", 
    "emit"
  ], 
  "bases": [
    "logging.StreamHandler"
  ]
}

### logging.FileHandler._open

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.FileHandler"
}

### logging.FileHandler.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.FileHandler"
}

### logging.FileHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.FileHandler"
}

### logging.Filter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### logging.Filter.filter

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Filter"
}

### logging.Filterer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "addFilter", 
    "filter", 
    "removeFilter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### logging.Filterer.addFilter

- Kind: method
- Signature: (self, filter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Filterer"
}

### logging.Filterer.filter

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Filterer"
}

### logging.Filterer.removeFilter

- Kind: method
- Signature: (self, filter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Filterer"
}

### logging.Formatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "converter", 
    "format", 
    "formatException", 
    "formatTime", 
    "usesTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### logging.Formatter.converter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

localtime([seconds]) -> (tm_year,tm_mon,tm_mday,tm_hour,tm_min,
                          tm_sec,tm_wday,tm_yday,tm_isdst)

Convert seconds since the Epoch to a time tuple expressing local time.
When 'seconds' is not passed in, convert the current time instead.

Attributes JSON:
{
  "owner_class": "logging.Formatter"
}

### logging.Formatter.format

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Formatter"
}

### logging.Formatter.formatException

- Kind: method
- Signature: (self, ei)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Formatter"
}

### logging.Formatter.formatTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Formatter"
}

### logging.Formatter.usesTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Formatter"
}

### logging.Handler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "acquire", 
    "close", 
    "createLock", 
    "emit", 
    "flush", 
    "format", 
    "get_name", 
    "handle", 
    "handleError", 
    "name", 
    "release", 
    "setFormatter", 
    "setLevel", 
    "set_name"
  ], 
  "bases": [
    "logging.Filterer"
  ]
}

### logging.Handler.acquire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Handler"
}

### logging.Handler.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Handler"
}

### logging.Handler.createLock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Handler"
}

### logging.Handler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Handler"
}

### logging.Handler.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Handler"
}

### logging.Handler.format

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Handler"
}

### logging.Handler.get_name

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Handler"
}

### logging.Handler.handle

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Handler"
}

### logging.Handler.handleError

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Handler"
}

### logging.Handler.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "logging.Handler"
}

### logging.Handler.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Handler"
}

### logging.Handler.setFormatter

- Kind: method
- Signature: (self, fmt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Handler"
}

### logging.Handler.setLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Handler"
}

### logging.Handler.set_name

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Handler"
}

### logging.INFO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.LogRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### logging.LogRecord.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.LogRecord"
}

### logging.Logger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_log", 
    "addHandler", 
    "callHandlers", 
    "critical", 
    "debug", 
    "error", 
    "exception", 
    "fatal", 
    "findCaller", 
    "getChild", 
    "getEffectiveLevel", 
    "handle", 
    "info", 
    "isEnabledFor", 
    "log", 
    "makeRecord", 
    "manager", 
    "removeHandler", 
    "root", 
    "setLevel", 
    "warn", 
    "warning"
  ], 
  "bases": [
    "logging.Filterer"
  ]
}

### logging.Logger._log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.addHandler

- Kind: method
- Signature: (self, hdlr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.callHandlers

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.critical

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.debug

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.error

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.exception

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.fatal

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.findCaller

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.getChild

- Kind: method
- Signature: (self, suffix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.getEffectiveLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.handle

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.info

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.isEnabledFor

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.log

- Kind: method
- Signature: (self, level, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.makeRecord

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.removeHandler

- Kind: method
- Signature: (self, hdlr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.setLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.warn

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.Logger.warning

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Logger"
}

### logging.LoggerAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "critical", 
    "debug", 
    "error", 
    "exception", 
    "info", 
    "isEnabledFor", 
    "log", 
    "process", 
    "warning"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### logging.LoggerAdapter.critical

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.LoggerAdapter"
}

### logging.LoggerAdapter.debug

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.LoggerAdapter"
}

### logging.LoggerAdapter.error

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.LoggerAdapter"
}

### logging.LoggerAdapter.exception

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.LoggerAdapter"
}

### logging.LoggerAdapter.info

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.LoggerAdapter"
}

### logging.LoggerAdapter.isEnabledFor

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.LoggerAdapter"
}

### logging.LoggerAdapter.log

- Kind: method
- Signature: (self, level, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.LoggerAdapter"
}

### logging.LoggerAdapter.process

- Kind: method
- Signature: (self, msg, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.LoggerAdapter"
}

### logging.LoggerAdapter.warning

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.LoggerAdapter"
}

### logging.Manager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_fixupChildren", 
    "_fixupParents", 
    "getLogger", 
    "setLoggerClass"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### logging.Manager._fixupChildren

- Kind: method
- Signature: (self, ph, alogger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Manager"
}

### logging.Manager._fixupParents

- Kind: method
- Signature: (self, alogger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Manager"
}

### logging.Manager.getLogger

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Manager"
}

### logging.Manager.setLoggerClass

- Kind: method
- Signature: (self, klass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.Manager"
}

### logging.NOTSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.NullHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "createLock", 
    "emit", 
    "handle"
  ], 
  "bases": [
    "logging.Handler"
  ]
}

### logging.NullHandler.createLock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.NullHandler"
}

### logging.NullHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.NullHandler"
}

### logging.NullHandler.handle

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.NullHandler"
}

### logging.PlaceHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "append"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### logging.PlaceHolder.append

- Kind: method
- Signature: (self, alogger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.PlaceHolder"
}

### logging.RootLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "logging.Logger"
  ]
}

### logging.StreamHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "emit", 
    "flush"
  ], 
  "bases": [
    "logging.Handler"
  ]
}

### logging.StreamHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.StreamHandler"
}

### logging.StreamHandler.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.StreamHandler"
}

### logging.WARN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.WARNING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging._acquireLock

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging._addHandlerRef

- Kind: function
- Signature: (handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging._checkLevel

- Kind: function
- Signature: (level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging._defaultFormatter

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_fmt", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "datefmt", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "logging.Formatter"
}

### logging._lock

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_RLock__owner", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_RLock__count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_RLock__block", 
      "type": "thread.lock"
    }
  ], 
  "class": "threading._RLock"
}

### logging._loggerClass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "HACK", 
    "NOTICE", 
    "TRACE", 
    "hack", 
    "notice", 
    "trace"
  ], 
  "bases": [
    "logging.Logger"
  ]
}

### logging._loggerClass.hack

- Kind: method
- Signature: (self, msg, *args, **kw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging._loggerClass"
}

### logging._loggerClass.notice

- Kind: method
- Signature: (self, msg, *args, **kw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging._loggerClass"
}

### logging._loggerClass.trace

- Kind: method
- Signature: (self, msg, *args, **kw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging._loggerClass"
}

### logging._releaseLock

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging._removeHandlerRef

- Kind: function
- Signature: (wr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging._showwarning

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging._srcfile

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### logging._startTime

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### logging._unicode

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### logging._warnings_showwarning

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.addLevelName

- Kind: function
- Signature: (level, levelName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.basicConfig

- Kind: function
- Signature: (**kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.captureWarnings

- Kind: function
- Signature: (capture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.critical

- Kind: function
- Signature: (msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.currentframe

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.debug

- Kind: function
- Signature: (msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.disable

- Kind: function
- Signature: (level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.error

- Kind: function
- Signature: (msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.exception

- Kind: function
- Signature: (msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.fatal

- Kind: function
- Signature: (msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.getLevelName

- Kind: function
- Signature: (level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.getLogger

- Kind: function
- Signature: (name=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.getLoggerClass

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.info

- Kind: function
- Signature: (msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.log

- Kind: function
- Signature: (level, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.logMultiprocessing

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.logProcesses

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.logThreads

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.makeLogRecord

- Kind: function
- Signature: (dict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.raiseExceptions

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.root

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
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
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "logging.RootLogger"
}

### logging.setLoggerClass

- Kind: function
- Signature: (klass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.shutdown

- Kind: function
- Signature: (handlerList=[<weakref at 00000000456F3138; to 'BWLogRedirectionHandler' at 00000000456F4548>)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.warn

- Kind: function
- Signature: (msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.warning

- Kind: function
- Signature: (msg, *args, **kwargs)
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

- logging.BufferingFormatter — DECLARES_METHOD → logging.BufferingFormatter.format (Runtime class dictionary)
- logging.BufferingFormatter — DECLARES_METHOD → logging.BufferingFormatter.formatFooter (Runtime class dictionary)
- logging.BufferingFormatter — DECLARES_METHOD → logging.BufferingFormatter.formatHeader (Runtime class dictionary)
- logging.BufferingFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- logging.FileHandler — DECLARES_METHOD → logging.FileHandler._open (Runtime class dictionary)
- logging.FileHandler — DECLARES_METHOD → logging.FileHandler.close (Runtime class dictionary)
- logging.FileHandler — DECLARES_METHOD → logging.FileHandler.emit (Runtime class dictionary)
- logging.FileHandler — INHERITS → logging.StreamHandler (Runtime class __bases__)
- logging.Filterer — DECLARES_METHOD → logging.Filterer.addFilter (Runtime class dictionary)
- logging.Filterer — DECLARES_METHOD → logging.Filterer.filter (Runtime class dictionary)
- logging.Filterer — DECLARES_METHOD → logging.Filterer.removeFilter (Runtime class dictionary)
- logging.Filterer — INHERITS → __builtin__.object (Runtime class __bases__)
- logging.Filter — DECLARES_METHOD → logging.Filter.filter (Runtime class dictionary)
- logging.Filter — INHERITS → __builtin__.object (Runtime class __bases__)
- logging.Formatter — DECLARES_METHOD → logging.Formatter.converter (Runtime class dictionary)
- logging.Formatter — DECLARES_METHOD → logging.Formatter.format (Runtime class dictionary)
- logging.Formatter — DECLARES_METHOD → logging.Formatter.formatException (Runtime class dictionary)
- logging.Formatter — DECLARES_METHOD → logging.Formatter.formatTime (Runtime class dictionary)
- logging.Formatter — DECLARES_METHOD → logging.Formatter.usesTime (Runtime class dictionary)
- logging.Formatter — INHERITS → __builtin__.object (Runtime class __bases__)
- logging.Handler — DECLARES_METHOD → logging.Handler.acquire (Runtime class dictionary)
- logging.Handler — DECLARES_METHOD → logging.Handler.close (Runtime class dictionary)
- logging.Handler — DECLARES_METHOD → logging.Handler.createLock (Runtime class dictionary)
- logging.Handler — DECLARES_METHOD → logging.Handler.emit (Runtime class dictionary)
- logging.Handler — DECLARES_METHOD → logging.Handler.flush (Runtime class dictionary)
- logging.Handler — DECLARES_METHOD → logging.Handler.format (Runtime class dictionary)
- logging.Handler — DECLARES_METHOD → logging.Handler.get_name (Runtime class dictionary)
- logging.Handler — DECLARES_METHOD → logging.Handler.handle (Runtime class dictionary)
- logging.Handler — DECLARES_METHOD → logging.Handler.handleError (Runtime class dictionary)
- logging.Handler — DECLARES_METHOD → logging.Handler.release (Runtime class dictionary)
- logging.Handler — DECLARES_METHOD → logging.Handler.setFormatter (Runtime class dictionary)
- logging.Handler — DECLARES_METHOD → logging.Handler.setLevel (Runtime class dictionary)
- logging.Handler — DECLARES_METHOD → logging.Handler.set_name (Runtime class dictionary)
- logging.Handler — DECLARES_PROPERTY → logging.Handler.name (Runtime property descriptor)
- logging.Handler — INHERITS → logging.Filterer (Runtime class __bases__)
- logging.LogRecord — DECLARES_METHOD → logging.LogRecord.getMessage (Runtime class dictionary)
- logging.LogRecord — INHERITS → __builtin__.object (Runtime class __bases__)
- logging.LoggerAdapter — DECLARES_METHOD → logging.LoggerAdapter.critical (Runtime class dictionary)
- logging.LoggerAdapter — DECLARES_METHOD → logging.LoggerAdapter.debug (Runtime class dictionary)
- logging.LoggerAdapter — DECLARES_METHOD → logging.LoggerAdapter.error (Runtime class dictionary)
- logging.LoggerAdapter — DECLARES_METHOD → logging.LoggerAdapter.exception (Runtime class dictionary)
- logging.LoggerAdapter — DECLARES_METHOD → logging.LoggerAdapter.info (Runtime class dictionary)
- logging.LoggerAdapter — DECLARES_METHOD → logging.LoggerAdapter.isEnabledFor (Runtime class dictionary)
- logging.LoggerAdapter — DECLARES_METHOD → logging.LoggerAdapter.log (Runtime class dictionary)
- logging.LoggerAdapter — DECLARES_METHOD → logging.LoggerAdapter.process (Runtime class dictionary)
- logging.LoggerAdapter — DECLARES_METHOD → logging.LoggerAdapter.warning (Runtime class dictionary)
- logging.LoggerAdapter — INHERITS → __builtin__.object (Runtime class __bases__)
- logging.Logger — DECLARES_METHOD → logging.Logger._log (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.addHandler (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.callHandlers (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.critical (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.debug (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.error (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.exception (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.fatal (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.findCaller (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.getChild (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.getEffectiveLevel (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.handle (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.info (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.isEnabledFor (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.log (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.makeRecord (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.removeHandler (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.setLevel (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.warn (Runtime class dictionary)
- logging.Logger — DECLARES_METHOD → logging.Logger.warning (Runtime class dictionary)
- logging.Logger — INHERITS → logging.Filterer (Runtime class __bases__)
- logging.Manager — DECLARES_METHOD → logging.Manager._fixupChildren (Runtime class dictionary)
- logging.Manager — DECLARES_METHOD → logging.Manager._fixupParents (Runtime class dictionary)
- logging.Manager — DECLARES_METHOD → logging.Manager.getLogger (Runtime class dictionary)
- logging.Manager — DECLARES_METHOD → logging.Manager.setLoggerClass (Runtime class dictionary)
- logging.Manager — INHERITS → __builtin__.object (Runtime class __bases__)
- logging.NullHandler — DECLARES_METHOD → logging.NullHandler.createLock (Runtime class dictionary)
- logging.NullHandler — DECLARES_METHOD → logging.NullHandler.emit (Runtime class dictionary)
- logging.NullHandler — DECLARES_METHOD → logging.NullHandler.handle (Runtime class dictionary)
- logging.NullHandler — INHERITS → logging.Handler (Runtime class __bases__)
- logging.PlaceHolder — DECLARES_METHOD → logging.PlaceHolder.append (Runtime class dictionary)
- logging.PlaceHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- logging.RootLogger — INHERITS → logging.Logger (Runtime class __bases__)
- logging.StreamHandler — DECLARES_METHOD → logging.StreamHandler.emit (Runtime class dictionary)
- logging.StreamHandler — DECLARES_METHOD → logging.StreamHandler.flush (Runtime class dictionary)
- logging.StreamHandler — INHERITS → logging.Handler (Runtime class __bases__)
- logging._loggerClass — DECLARES_METHOD → logging._loggerClass.hack (Runtime class dictionary)
- logging._loggerClass — DECLARES_METHOD → logging._loggerClass.notice (Runtime class dictionary)
- logging._loggerClass — DECLARES_METHOD → logging._loggerClass.trace (Runtime class dictionary)
- logging._loggerClass — INHERITS → logging.Logger (Runtime class __bases__)
- logging — EXPOSES_RUNTIME_INSTANCE → logging.Formatter (Instance found in module global namespace)
- logging — EXPOSES_RUNTIME_INSTANCE → logging.RootLogger (Instance found in module global namespace)
- logging — EXPOSES_RUNTIME_INSTANCE → threading._RLock (Instance found in module global namespace)
- logging — IMPORTS → atexit (Runtime module namespace reference)
- logging — IMPORTS → cStringIO (Runtime module namespace reference)
- logging — IMPORTS → codecs (Runtime module namespace reference)
- logging — IMPORTS → collections (Runtime module namespace reference)
- logging — IMPORTS → logging.config (Runtime module namespace reference)
- logging — IMPORTS → logging.handlers (Runtime module namespace reference)
- logging — IMPORTS → os (Runtime module namespace reference)
- logging — IMPORTS → sys (Runtime module namespace reference)
- logging — IMPORTS → thread (Runtime module namespace reference)
- logging — IMPORTS → threading (Runtime module namespace reference)
- logging — IMPORTS → time (Runtime module namespace reference)
- logging — IMPORTS → traceback (Runtime module namespace reference)
- logging — IMPORTS → warnings (Runtime module namespace reference)
- logging — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:51Z | runtime_introspection | Read-only REPL inventory: 134 symbols and 104 relationships.
- 2026-12-13T12:13:23Z | runtime_introspection | Read-only REPL inventory: 134 symbols and 104 relationships.
