# web.web_client_api runtime API

- Module: web.web_client_api
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:27Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### web.web_client_api

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "CommandHandler", 
    "Event", 
    "Field", 
    "FunctionType", 
    "ISchemeMeta", 
    "Schema", 
    "Schema2Command", 
    "SoftException", 
    "SubCommand", 
    "W2CSchema", 
    "W2CSchemaMeta", 
    "WebCommandException", 
    "WebCommandHandler", 
    "WebCommandSchema", 
    "_CallbackDispatcher", 
    "_OverriddenMeta", 
    "_TypeType", 
    "_W2CApi", 
    "_logger", 
    "_makeOverriddenSchema", 
    "absolute_import", 
    "arenas", 
    "basestring", 
    "battle_pass", 
    "battle_royale", 
    "blueprints_convert_sale", 
    "chain", 
    "clans", 
    "common", 
    "createCommandHandler", 
    "createSubCommandsHandler", 
    "exchange", 
    "frontline", 
    "getargspec", 
    "hero_tank", 
    "inspect", 
    "instantiateCommand", 
    "iteritems", 
    "itervalues", 
    "json", 
    "live_ops_web_events", 
    "logging", 
    "loot_boxes_system", 
    "partial", 
    "platform", 
    "promo", 
    "quests", 
    "ranked_battles", 
    "reactive_comm", 
    "referral_program", 
    "request", 
    "rewards", 
    "seniority_awards", 
    "shop", 
    "social", 
    "sound", 
    "strongholds", 
    "typing", 
    "ui", 
    "uilogging", 
    "uniprof", 
    "vehicles", 
    "w2c", 
    "w2capi", 
    "weakref", 
    "webApiCollection", 
    "with_metaclass"
  ]
}

### web.web_client_api.CommandHandler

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

### web.web_client_api.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### web.web_client_api.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.FunctionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

function(code, globals[, name[, argdefs[, closure]]])

Create a function object from a code object and a dictionary.
The optional name string overrides the name from the code object.
The optional argdefs tuple specifies the default argument values.
The optional closure tuple supplies the bindings for free variables.

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "func_closure", 
    "func_code", 
    "func_defaults", 
    "func_dict", 
    "func_doc", 
    "func_globals", 
    "func_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ISchemeMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "setDefault", 
    "toObject", 
    "validate"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

### web.web_client_api.ISchemeMeta.setDefault

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ISchemeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ISchemeMeta.toObject

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ISchemeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ISchemeMeta.validate

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ISchemeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.Schema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "instantiate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.Schema.instantiate

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.Schema", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.Schema2Command

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.Schema2Command.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.Schema2Command", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.SoftException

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

### web.web_client_api.SubCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "handler", 
    "hasHandler", 
    "hasSubSchema", 
    "subSchema"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.SubCommand.hasHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.SubCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.SubCommand.hasSubSchema

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.SubCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.W2CSchemaMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_W2CSchemaMeta__validateField", 
    "setDefault", 
    "toObject", 
    "validate"
  ], 
  "bases": [
    "web.web_client_api.ISchemeMeta"
  ]
}

### web.web_client_api.W2CSchemaMeta._W2CSchemaMeta__validateField

- Kind: method
- Signature: (schema, key, data, required)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.W2CSchemaMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "schema", 
      "key", 
      "data", 
      "required"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.W2CSchemaMeta.setDefault

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.W2CSchemaMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.W2CSchemaMeta.toObject

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.W2CSchemaMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.W2CSchemaMeta.validate

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.W2CSchemaMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.WebCommandException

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

### web.web_client_api.WebCommandHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_WebCommandHandler__createCtx", 
    "addHandler", 
    "addHandlers", 
    "fini", 
    "handleCommand", 
    "handleWebCommand", 
    "removeHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.WebCommandHandler._WebCommandHandler__createCtx

- Kind: method
- Signature: (self, commandName, webId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.WebCommandHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "commandName", 
      "webId"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.WebCommandHandler.addHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.WebCommandHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.WebCommandHandler.addHandlers

- Kind: method
- Signature: (self, handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.WebCommandHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handlers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.WebCommandHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.WebCommandHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.WebCommandHandler.handleCommand

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.WebCommandHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.WebCommandHandler.handleWebCommand

- Kind: method
- Signature: (self, webCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.WebCommandHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "webCommand"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.WebCommandHandler.removeHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.WebCommandHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.WebCommandSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "command", 
    "params", 
    "web_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api._CallbackDispatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "call", 
    "callback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api._CallbackDispatcher.call

- Kind: method
- Signature: (self, callers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api._CallbackDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api._CallbackDispatcher.callback

- Kind: method
- Signature: (self, arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api._CallbackDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api._OverriddenMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "web.web_client_api.W2CSchemaMeta"
  ]
}

### web.web_client_api._TypeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api._W2CApi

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

### web.web_client_api._logger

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

### web.web_client_api._makeOverriddenSchema

- Kind: function
- Signature: (key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.basestring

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

### web.web_client_api.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.createCommandHandler

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "commandName", 
      "commandSchema", 
      "handlerFunc", 
      "finiHandlerFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.createSubCommandsHandler

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "commandName", 
      "commandSchema", 
      "keyField", 
      "subCommands", 
      "finiHandlerFunc"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.getargspec

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/backport/inspect.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.instantiateCommand

- Kind: function
- Signature: (schema, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "schema", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### web.web_client_api.itervalues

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
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### web.web_client_api.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "key", 
      "finiHandlerName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.webApiCollection

- Kind: function
- Signature: (*apiProviders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### web.web_client_api.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/patched_future.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- web.web_client_api.CommandHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.Event — DECLARES_METHOD → web.web_client_api.Event.clear (Runtime class dictionary)
- web.web_client_api.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- web.web_client_api.Field — DECLARES_METHOD → web.web_client_api.Field.hasType (Runtime class dictionary)
- web.web_client_api.Field — DECLARES_METHOD → web.web_client_api.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.FunctionType — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ISchemeMeta — DECLARES_METHOD → web.web_client_api.ISchemeMeta.setDefault (Runtime class dictionary)
- web.web_client_api.ISchemeMeta — DECLARES_METHOD → web.web_client_api.ISchemeMeta.toObject (Runtime class dictionary)
- web.web_client_api.ISchemeMeta — DECLARES_METHOD → web.web_client_api.ISchemeMeta.validate (Runtime class dictionary)
- web.web_client_api.ISchemeMeta — INHERITS → __builtin__.type (Runtime class __bases__)
- web.web_client_api.Schema2Command — DECLARES_METHOD → web.web_client_api.Schema2Command.clear (Runtime class dictionary)
- web.web_client_api.Schema2Command — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.Schema — DECLARES_METHOD → web.web_client_api.Schema.instantiate (Runtime class dictionary)
- web.web_client_api.Schema — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- web.web_client_api.SubCommand — DECLARES_METHOD → web.web_client_api.SubCommand.hasHandler (Runtime class dictionary)
- web.web_client_api.SubCommand — DECLARES_METHOD → web.web_client_api.SubCommand.hasSubSchema (Runtime class dictionary)
- web.web_client_api.SubCommand — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.W2CSchemaMeta — DECLARES_METHOD → web.web_client_api.W2CSchemaMeta._W2CSchemaMeta__validateField (Runtime class dictionary)
- web.web_client_api.W2CSchemaMeta — DECLARES_METHOD → web.web_client_api.W2CSchemaMeta.setDefault (Runtime class dictionary)
- web.web_client_api.W2CSchemaMeta — DECLARES_METHOD → web.web_client_api.W2CSchemaMeta.toObject (Runtime class dictionary)
- web.web_client_api.W2CSchemaMeta — DECLARES_METHOD → web.web_client_api.W2CSchemaMeta.validate (Runtime class dictionary)
- web.web_client_api.W2CSchemaMeta — INHERITS → web.web_client_api.ISchemeMeta (Runtime class __bases__)
- web.web_client_api.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.WebCommandException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.WebCommandHandler — DECLARES_METHOD → web.web_client_api.WebCommandHandler._WebCommandHandler__createCtx (Runtime class dictionary)
- web.web_client_api.WebCommandHandler — DECLARES_METHOD → web.web_client_api.WebCommandHandler.addHandler (Runtime class dictionary)
- web.web_client_api.WebCommandHandler — DECLARES_METHOD → web.web_client_api.WebCommandHandler.addHandlers (Runtime class dictionary)
- web.web_client_api.WebCommandHandler — DECLARES_METHOD → web.web_client_api.WebCommandHandler.fini (Runtime class dictionary)
- web.web_client_api.WebCommandHandler — DECLARES_METHOD → web.web_client_api.WebCommandHandler.handleCommand (Runtime class dictionary)
- web.web_client_api.WebCommandHandler — DECLARES_METHOD → web.web_client_api.WebCommandHandler.handleWebCommand (Runtime class dictionary)
- web.web_client_api.WebCommandHandler — DECLARES_METHOD → web.web_client_api.WebCommandHandler.removeHandler (Runtime class dictionary)
- web.web_client_api.WebCommandHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.WebCommandSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api._CallbackDispatcher — DECLARES_METHOD → web.web_client_api._CallbackDispatcher.call (Runtime class dictionary)
- web.web_client_api._CallbackDispatcher — DECLARES_METHOD → web.web_client_api._CallbackDispatcher.callback (Runtime class dictionary)
- web.web_client_api._CallbackDispatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api._OverriddenMeta — INHERITS → web.web_client_api.W2CSchemaMeta (Runtime class __bases__)
- web.web_client_api._TypeType — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api._W2CApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- web.web_client_api — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- web.web_client_api — IMPORTS → inspect (Runtime module namespace reference)
- web.web_client_api — IMPORTS → json (Runtime module namespace reference)
- web.web_client_api — IMPORTS → logging (Runtime module namespace reference)
- web.web_client_api — IMPORTS → typing (Runtime module namespace reference)
- web.web_client_api — IMPORTS → weakref (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.arenas (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.battle_pass (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.battle_royale (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.blueprints_convert_sale (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.clans (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.common (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.exchange (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.frontline (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.hero_tank (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.live_ops_web_events (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.loot_boxes_system (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.platform (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.promo (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.quests (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.ranked_battles (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.reactive_comm (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.referral_program (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.request (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.rewards (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.seniority_awards (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.shop (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.social (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.sound (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.strongholds (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.ui (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.uilogging (Runtime module namespace reference)
- web.web_client_api — IMPORTS → web.web_client_api.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:27Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 78 relationships.
