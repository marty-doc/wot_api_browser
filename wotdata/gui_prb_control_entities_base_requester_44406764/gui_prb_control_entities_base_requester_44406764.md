# gui.prb_control.entities.base.requester runtime API

- Module: gui.prb_control.entities.base.requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:57Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "IPrbListRequester", 
    "IUnitRequestProcessor"
  ]
}

### gui.prb_control.entities.base.requester.IPrbListRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.requester.IPrbListRequester.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.requester.IPrbListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/requester.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.requester.IPrbListRequester.start

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.requester.IPrbListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/requester.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.requester.IPrbListRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.requester.IPrbListRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/requester.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.requester.IUnitRequestProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doRawRequest", 
    "doRequest", 
    "doRequestChain", 
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.requester.IUnitRequestProcessor.doRawRequest

- Kind: method
- Signature: (self, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.requester.IUnitRequestProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "methodName"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/requester.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.entities.base.requester.IUnitRequestProcessor.doRequest

- Kind: method
- Signature: (self, ctx, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.requester.IUnitRequestProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "methodName"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/requester.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.entities.base.requester.IUnitRequestProcessor.doRequestChain

- Kind: method
- Signature: (self, ctx, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.requester.IUnitRequestProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "chain"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/requester.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.requester.IUnitRequestProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.requester.IUnitRequestProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/requester.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.requester.IUnitRequestProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.requester.IUnitRequestProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/requester.py", 
    "first_line": 30, 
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

- gui.prb_control.entities.base.requester.IPrbListRequester — DECLARES_METHOD → gui.prb_control.entities.base.requester.IPrbListRequester.request (Runtime class dictionary)
- gui.prb_control.entities.base.requester.IPrbListRequester — DECLARES_METHOD → gui.prb_control.entities.base.requester.IPrbListRequester.start (Runtime class dictionary)
- gui.prb_control.entities.base.requester.IPrbListRequester — DECLARES_METHOD → gui.prb_control.entities.base.requester.IPrbListRequester.stop (Runtime class dictionary)
- gui.prb_control.entities.base.requester.IPrbListRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.requester.IUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.base.requester.IUnitRequestProcessor.doRawRequest (Runtime class dictionary)
- gui.prb_control.entities.base.requester.IUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.base.requester.IUnitRequestProcessor.doRequest (Runtime class dictionary)
- gui.prb_control.entities.base.requester.IUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.base.requester.IUnitRequestProcessor.doRequestChain (Runtime class dictionary)
- gui.prb_control.entities.base.requester.IUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.base.requester.IUnitRequestProcessor.fini (Runtime class dictionary)
- gui.prb_control.entities.base.requester.IUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.base.requester.IUnitRequestProcessor.init (Runtime class dictionary)
- gui.prb_control.entities.base.requester.IUnitRequestProcessor — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:57Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
