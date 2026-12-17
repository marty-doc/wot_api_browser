# messenger.proto.xmpp.extensions.shared_handlers runtime API

- Module: messenger.proto.xmpp.extensions.shared_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:25Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.extensions.shared_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "IQChildHandler", 
    "IQHandler", 
    "ProxyHandler", 
    "PyHandler", 
    "absolute_import"
  ]
}

### messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_index", 
    "getFilterString", 
    "handleTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

### messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/shared_handlers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler.handleTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/shared_handlers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_handlers.IQHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getFilterString"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

### messenger.proto.xmpp.extensions.shared_handlers.IQHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_handlers.IQHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/shared_handlers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_handlers.ProxyHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getFilterString"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

### messenger.proto.xmpp.extensions.shared_handlers.ProxyHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_handlers.ProxyHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/shared_handlers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_handlers.PyHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ext", 
    "clear", 
    "getFilterString", 
    "handleTag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.shared_handlers.PyHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_handlers.PyHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_handlers.PyHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_handlers.PyHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_handlers.PyHandler.handleTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_handlers.PyHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 207, 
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

- messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler.handleTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler — INHERITS → messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.shared_handlers.IQHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_handlers.IQHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_handlers.IQHandler — INHERITS → messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.shared_handlers.ProxyHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_handlers.ProxyHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_handlers.ProxyHandler — INHERITS → messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.shared_handlers.PyHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_handlers.PyHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_handlers.PyHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_handlers.PyHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_handlers.PyHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_handlers.PyHandler.handleTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_handlers.PyHandler — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:25Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
