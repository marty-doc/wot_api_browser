# gui.prb_control.entities.base.requester runtime API

- Module: gui.prb_control.entities.base.requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:46Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 7, 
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
  "owner_class": "gui.prb_control.entities.base.requester.IPrbListRequester"
}

### gui.prb_control.entities.base.requester.IPrbListRequester.start

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.requester.IPrbListRequester"
}

### gui.prb_control.entities.base.requester.IPrbListRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.requester.IPrbListRequester"
}

### gui.prb_control.entities.base.requester.IUnitRequestProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "gui.prb_control.entities.base.requester.IUnitRequestProcessor"
}

### gui.prb_control.entities.base.requester.IUnitRequestProcessor.doRequest

- Kind: method
- Signature: (self, ctx, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.requester.IUnitRequestProcessor"
}

### gui.prb_control.entities.base.requester.IUnitRequestProcessor.doRequestChain

- Kind: method
- Signature: (self, ctx, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.requester.IUnitRequestProcessor"
}

### gui.prb_control.entities.base.requester.IUnitRequestProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.requester.IUnitRequestProcessor"
}

### gui.prb_control.entities.base.requester.IUnitRequestProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.requester.IUnitRequestProcessor"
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

- 2026-12-13T12:25:46Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
