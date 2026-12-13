# logging.config runtime API

- Module: logging.config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:48Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### logging.config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "BaseConfigurator", 
    "ConvertingDict", 
    "ConvertingList", 
    "ConvertingMixin", 
    "ConvertingTuple", 
    "DEFAULT_LOGGING_CONFIG_PORT", 
    "DictConfigurator", 
    "IDENTIFIER", 
    "RESET_ERROR", 
    "StreamRequestHandler", 
    "ThreadingTCPServer", 
    "_create_formatters", 
    "_encoded", 
    "_install_handlers", 
    "_install_loggers", 
    "_listener", 
    "_resolve", 
    "_strip_spaces", 
    "cStringIO", 
    "dictConfig", 
    "dictConfigClass", 
    "errno", 
    "fileConfig", 
    "io", 
    "listen", 
    "logging", 
    "os", 
    "re", 
    "socket", 
    "stopListening", 
    "struct", 
    "sys", 
    "thread", 
    "threading", 
    "traceback", 
    "types", 
    "valid_ident"
  ]
}

### logging.config.BaseConfigurator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "CONVERT_PATTERN", 
    "DIGIT_PATTERN", 
    "DOT_PATTERN", 
    "INDEX_PATTERN", 
    "WORD_PATTERN", 
    "as_tuple", 
    "cfg_convert", 
    "configure_custom", 
    "convert", 
    "ext_convert", 
    "importer", 
    "resolve", 
    "value_converters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### logging.config.BaseConfigurator.as_tuple

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.BaseConfigurator"
}

### logging.config.BaseConfigurator.cfg_convert

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.BaseConfigurator"
}

### logging.config.BaseConfigurator.configure_custom

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.BaseConfigurator"
}

### logging.config.BaseConfigurator.convert

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.BaseConfigurator"
}

### logging.config.BaseConfigurator.ext_convert

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.BaseConfigurator"
}

### logging.config.BaseConfigurator.importer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

__import__(name, globals={}, locals={}, fromlist=[], level=-1) -> module

Import a module. Because this function is meant for use by the Python
interpreter and not for general use, it is better to use
importlib.import_module() to programmatically import a module.

The globals argument is only used to determine the context;
they are not modified.  The locals argument is unused.  The fromlist
should be a list of names to emulate ``from name import ...'', or an
empty list to emulate ``import name''.
When importing a module from a package, note that __import__('A.B', ...)
returns package A when fromlist is empty, but its submodule B when
fromlist is not empty.  The level argument is used to determine whether to
perform absolute or relative imports: 0 is absolute, while a positive number
is the number of parent directories to search relative to the current module.

Attributes JSON:
{
  "owner_class": "logging.config.BaseConfigurator"
}

### logging.config.BaseConfigurator.resolve

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.BaseConfigurator"
}

### logging.config.ConvertingDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "get", 
    "pop"
  ], 
  "bases": [
    "__builtin__.dict", 
    "logging.config.ConvertingMixin"
  ]
}

### logging.config.ConvertingDict.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.ConvertingDict"
}

### logging.config.ConvertingDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.ConvertingDict"
}

### logging.config.ConvertingList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "pop"
  ], 
  "bases": [
    "__builtin__.list", 
    "logging.config.ConvertingMixin"
  ]
}

### logging.config.ConvertingList.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.ConvertingList"
}

### logging.config.ConvertingMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "convert", 
    "convert_with_key"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### logging.config.ConvertingMixin.convert

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.ConvertingMixin"
}

### logging.config.ConvertingMixin.convert_with_key

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.ConvertingMixin"
}

### logging.config.ConvertingTuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.tuple", 
    "logging.config.ConvertingMixin"
  ]
}

### logging.config.DEFAULT_LOGGING_CONFIG_PORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.config.DictConfigurator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "add_filters", 
    "add_handlers", 
    "common_logger_config", 
    "configure", 
    "configure_filter", 
    "configure_formatter", 
    "configure_handler", 
    "configure_logger", 
    "configure_root"
  ], 
  "bases": [
    "logging.config.BaseConfigurator"
  ]
}

### logging.config.DictConfigurator.add_filters

- Kind: method
- Signature: (self, filterer, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.DictConfigurator"
}

### logging.config.DictConfigurator.add_handlers

- Kind: method
- Signature: (self, logger, handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.DictConfigurator"
}

### logging.config.DictConfigurator.common_logger_config

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.DictConfigurator"
}

### logging.config.DictConfigurator.configure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.DictConfigurator"
}

### logging.config.DictConfigurator.configure_filter

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.DictConfigurator"
}

### logging.config.DictConfigurator.configure_formatter

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.DictConfigurator"
}

### logging.config.DictConfigurator.configure_handler

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.DictConfigurator"
}

### logging.config.DictConfigurator.configure_logger

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.DictConfigurator"
}

### logging.config.DictConfigurator.configure_root

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.DictConfigurator"
}

### logging.config.RESET_ERROR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### logging.config.StreamRequestHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "disable_nagle_algorithm", 
    "finish", 
    "rbufsize", 
    "setup", 
    "timeout", 
    "wbufsize"
  ], 
  "bases": [
    "SocketServer.BaseRequestHandler"
  ]
}

### logging.config.StreamRequestHandler.finish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.StreamRequestHandler"
}

### logging.config.StreamRequestHandler.setup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.StreamRequestHandler"
}

### logging.config.ThreadingTCPServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ThreadingMixIn", 
    "SocketServer.TCPServer"
  ]
}

### logging.config._create_formatters

- Kind: function
- Signature: (cp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.config._encoded

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.config._install_handlers

- Kind: function
- Signature: (cp, formatters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.config._install_loggers

- Kind: function
- Signature: (cp, handlers, disable_existing_loggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.config._listener

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### logging.config._resolve

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.config._strip_spaces

- Kind: function
- Signature: (alist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.config.dictConfig

- Kind: function
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.config.dictConfigClass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "add_filters", 
    "add_handlers", 
    "common_logger_config", 
    "configure", 
    "configure_filter", 
    "configure_formatter", 
    "configure_handler", 
    "configure_logger", 
    "configure_root"
  ], 
  "bases": [
    "logging.config.BaseConfigurator"
  ]
}

### logging.config.dictConfigClass.add_filters

- Kind: method
- Signature: (self, filterer, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.dictConfigClass"
}

### logging.config.dictConfigClass.add_handlers

- Kind: method
- Signature: (self, logger, handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.dictConfigClass"
}

### logging.config.dictConfigClass.common_logger_config

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.dictConfigClass"
}

### logging.config.dictConfigClass.configure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.dictConfigClass"
}

### logging.config.dictConfigClass.configure_filter

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.dictConfigClass"
}

### logging.config.dictConfigClass.configure_formatter

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.dictConfigClass"
}

### logging.config.dictConfigClass.configure_handler

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.dictConfigClass"
}

### logging.config.dictConfigClass.configure_logger

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.dictConfigClass"
}

### logging.config.dictConfigClass.configure_root

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "logging.config.dictConfigClass"
}

### logging.config.fileConfig

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.config.listen

- Kind: function
- Signature: (port=9030)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.config.stopListening

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### logging.config.valid_ident

- Kind: function
- Signature: (s)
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

- logging.config.BaseConfigurator — DECLARES_METHOD → logging.config.BaseConfigurator.as_tuple (Runtime class dictionary)
- logging.config.BaseConfigurator — DECLARES_METHOD → logging.config.BaseConfigurator.cfg_convert (Runtime class dictionary)
- logging.config.BaseConfigurator — DECLARES_METHOD → logging.config.BaseConfigurator.configure_custom (Runtime class dictionary)
- logging.config.BaseConfigurator — DECLARES_METHOD → logging.config.BaseConfigurator.convert (Runtime class dictionary)
- logging.config.BaseConfigurator — DECLARES_METHOD → logging.config.BaseConfigurator.ext_convert (Runtime class dictionary)
- logging.config.BaseConfigurator — DECLARES_METHOD → logging.config.BaseConfigurator.importer (Runtime class dictionary)
- logging.config.BaseConfigurator — DECLARES_METHOD → logging.config.BaseConfigurator.resolve (Runtime class dictionary)
- logging.config.BaseConfigurator — INHERITS → __builtin__.object (Runtime class __bases__)
- logging.config.ConvertingDict — DECLARES_METHOD → logging.config.ConvertingDict.get (Runtime class dictionary)
- logging.config.ConvertingDict — DECLARES_METHOD → logging.config.ConvertingDict.pop (Runtime class dictionary)
- logging.config.ConvertingDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- logging.config.ConvertingDict — INHERITS → logging.config.ConvertingMixin (Runtime class __bases__)
- logging.config.ConvertingList — DECLARES_METHOD → logging.config.ConvertingList.pop (Runtime class dictionary)
- logging.config.ConvertingList — INHERITS → __builtin__.list (Runtime class __bases__)
- logging.config.ConvertingList — INHERITS → logging.config.ConvertingMixin (Runtime class __bases__)
- logging.config.ConvertingMixin — DECLARES_METHOD → logging.config.ConvertingMixin.convert (Runtime class dictionary)
- logging.config.ConvertingMixin — DECLARES_METHOD → logging.config.ConvertingMixin.convert_with_key (Runtime class dictionary)
- logging.config.ConvertingMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- logging.config.ConvertingTuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- logging.config.ConvertingTuple — INHERITS → logging.config.ConvertingMixin (Runtime class __bases__)
- logging.config.DictConfigurator — DECLARES_METHOD → logging.config.DictConfigurator.add_filters (Runtime class dictionary)
- logging.config.DictConfigurator — DECLARES_METHOD → logging.config.DictConfigurator.add_handlers (Runtime class dictionary)
- logging.config.DictConfigurator — DECLARES_METHOD → logging.config.DictConfigurator.common_logger_config (Runtime class dictionary)
- logging.config.DictConfigurator — DECLARES_METHOD → logging.config.DictConfigurator.configure (Runtime class dictionary)
- logging.config.DictConfigurator — DECLARES_METHOD → logging.config.DictConfigurator.configure_filter (Runtime class dictionary)
- logging.config.DictConfigurator — DECLARES_METHOD → logging.config.DictConfigurator.configure_formatter (Runtime class dictionary)
- logging.config.DictConfigurator — DECLARES_METHOD → logging.config.DictConfigurator.configure_handler (Runtime class dictionary)
- logging.config.DictConfigurator — DECLARES_METHOD → logging.config.DictConfigurator.configure_logger (Runtime class dictionary)
- logging.config.DictConfigurator — DECLARES_METHOD → logging.config.DictConfigurator.configure_root (Runtime class dictionary)
- logging.config.DictConfigurator — INHERITS → logging.config.BaseConfigurator (Runtime class __bases__)
- logging.config.StreamRequestHandler — DECLARES_METHOD → logging.config.StreamRequestHandler.finish (Runtime class dictionary)
- logging.config.StreamRequestHandler — DECLARES_METHOD → logging.config.StreamRequestHandler.setup (Runtime class dictionary)
- logging.config.StreamRequestHandler — INHERITS → SocketServer.BaseRequestHandler (Runtime class __bases__)
- logging.config.ThreadingTCPServer — INHERITS → SocketServer.TCPServer (Runtime class __bases__)
- logging.config.ThreadingTCPServer — INHERITS → SocketServer.ThreadingMixIn (Runtime class __bases__)
- logging.config.dictConfigClass — DECLARES_METHOD → logging.config.dictConfigClass.add_filters (Runtime class dictionary)
- logging.config.dictConfigClass — DECLARES_METHOD → logging.config.dictConfigClass.add_handlers (Runtime class dictionary)
- logging.config.dictConfigClass — DECLARES_METHOD → logging.config.dictConfigClass.common_logger_config (Runtime class dictionary)
- logging.config.dictConfigClass — DECLARES_METHOD → logging.config.dictConfigClass.configure (Runtime class dictionary)
- logging.config.dictConfigClass — DECLARES_METHOD → logging.config.dictConfigClass.configure_filter (Runtime class dictionary)
- logging.config.dictConfigClass — DECLARES_METHOD → logging.config.dictConfigClass.configure_formatter (Runtime class dictionary)
- logging.config.dictConfigClass — DECLARES_METHOD → logging.config.dictConfigClass.configure_handler (Runtime class dictionary)
- logging.config.dictConfigClass — DECLARES_METHOD → logging.config.dictConfigClass.configure_logger (Runtime class dictionary)
- logging.config.dictConfigClass — DECLARES_METHOD → logging.config.dictConfigClass.configure_root (Runtime class dictionary)
- logging.config.dictConfigClass — INHERITS → logging.config.BaseConfigurator (Runtime class __bases__)
- logging.config — IMPORTS → cStringIO (Runtime module namespace reference)
- logging.config — IMPORTS → errno (Runtime module namespace reference)
- logging.config — IMPORTS → io (Runtime module namespace reference)
- logging.config — IMPORTS → logging (Runtime module namespace reference)
- logging.config — IMPORTS → os (Runtime module namespace reference)
- logging.config — IMPORTS → re (Runtime module namespace reference)
- logging.config — IMPORTS → socket (Runtime module namespace reference)
- logging.config — IMPORTS → struct (Runtime module namespace reference)
- logging.config — IMPORTS → sys (Runtime module namespace reference)
- logging.config — IMPORTS → thread (Runtime module namespace reference)
- logging.config — IMPORTS → threading (Runtime module namespace reference)
- logging.config — IMPORTS → traceback (Runtime module namespace reference)
- logging.config — IMPORTS → types (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:48Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 58 relationships.
