# gui.platform.base.requester runtime API

- Module: gui.platform.base.requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:36Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### gui.platform.base.requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AsyncReturn", 
    "Pending", 
    "PlatformRequester", 
    "REQUEST_TIMEOUT", 
    "Request", 
    "SequenceIDGenerator", 
    "Waiting", 
    "logger", 
    "sys", 
    "typing", 
    "wg_async"
  ]
}

### gui.platform.base.requester.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.platform.base.requester.Pending

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_event", 
    "_logger", 
    "_request", 
    "_response", 
    "release", 
    "requestId", 
    "wait"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.base.requester.Pending.release

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Pending"
}

### gui.platform.base.requester.Pending.requestId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.requester.Pending"
}

### gui.platform.base.requester.Pending.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Pending"
}

### gui.platform.base.requester.PlatformRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.base.requester.PlatformRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.PlatformRequester"
}

### gui.platform.base.requester.PlatformRequester.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.PlatformRequester"
}

### gui.platform.base.requester.REQUEST_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.platform.base.requester.Request

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_Request__loadResponse", 
    "_fetchUrl", 
    "_getAccessTokenData", 
    "_logger", 
    "_pollResponseCallback", 
    "_solvePoW", 
    "cancel", 
    "isCanceled", 
    "params", 
    "requestId", 
    "send", 
    "webCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.base.requester.Request._Request__loadResponse

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Request"
}

### gui.platform.base.requester.Request._fetchUrl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Request"
}

### gui.platform.base.requester.Request._getAccessTokenData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Request"
}

### gui.platform.base.requester.Request._pollResponseCallback

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Request"
}

### gui.platform.base.requester.Request._solvePoW

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Request"
}

### gui.platform.base.requester.Request.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Request"
}

### gui.platform.base.requester.Request.send

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Request"
}

### gui.platform.base.requester.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.base.requester.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.SequenceIDGenerator"
}

### gui.platform.base.requester.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.requester.SequenceIDGenerator"
}

### gui.platform.base.requester.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.SequenceIDGenerator"
}

### gui.platform.base.requester.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.SequenceIDGenerator"
}

### gui.platform.base.requester.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.requester.SequenceIDGenerator"
}

### gui.platform.base.requester.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.base.requester.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Waiting"
}

### gui.platform.base.requester.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Waiting"
}

### gui.platform.base.requester.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Waiting"
}

### gui.platform.base.requester.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Waiting"
}

### gui.platform.base.requester.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Waiting"
}

### gui.platform.base.requester.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Waiting"
}

### gui.platform.base.requester.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Waiting"
}

### gui.platform.base.requester.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Waiting"
}

### gui.platform.base.requester.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Waiting"
}

### gui.platform.base.requester.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Waiting"
}

### gui.platform.base.requester.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Waiting"
}

### gui.platform.base.requester.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Waiting"
}

### gui.platform.base.requester.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Waiting"
}

### gui.platform.base.requester.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Waiting"
}

### gui.platform.base.requester.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Waiting"
}

### gui.platform.base.requester.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.requester.Waiting"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.base.requester.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.platform.base.requester.Pending — DECLARES_METHOD → gui.platform.base.requester.Pending.release (Runtime class dictionary)
- gui.platform.base.requester.Pending — DECLARES_METHOD → gui.platform.base.requester.Pending.wait (Runtime class dictionary)
- gui.platform.base.requester.Pending — DECLARES_PROPERTY → gui.platform.base.requester.Pending.requestId (Runtime property descriptor)
- gui.platform.base.requester.Pending — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.requester.PlatformRequester — DECLARES_METHOD → gui.platform.base.requester.PlatformRequester.clear (Runtime class dictionary)
- gui.platform.base.requester.PlatformRequester — DECLARES_METHOD → gui.platform.base.requester.PlatformRequester.request (Runtime class dictionary)
- gui.platform.base.requester.PlatformRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.requester.Request — DECLARES_METHOD → gui.platform.base.requester.Request._Request__loadResponse (Runtime class dictionary)
- gui.platform.base.requester.Request — DECLARES_METHOD → gui.platform.base.requester.Request._fetchUrl (Runtime class dictionary)
- gui.platform.base.requester.Request — DECLARES_METHOD → gui.platform.base.requester.Request._getAccessTokenData (Runtime class dictionary)
- gui.platform.base.requester.Request — DECLARES_METHOD → gui.platform.base.requester.Request._pollResponseCallback (Runtime class dictionary)
- gui.platform.base.requester.Request — DECLARES_METHOD → gui.platform.base.requester.Request._solvePoW (Runtime class dictionary)
- gui.platform.base.requester.Request — DECLARES_METHOD → gui.platform.base.requester.Request.cancel (Runtime class dictionary)
- gui.platform.base.requester.Request — DECLARES_METHOD → gui.platform.base.requester.Request.send (Runtime class dictionary)
- gui.platform.base.requester.Request — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.requester.SequenceIDGenerator — DECLARES_METHOD → gui.platform.base.requester.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.platform.base.requester.SequenceIDGenerator — DECLARES_METHOD → gui.platform.base.requester.SequenceIDGenerator.max (Runtime class dictionary)
- gui.platform.base.requester.SequenceIDGenerator — DECLARES_METHOD → gui.platform.base.requester.SequenceIDGenerator.next (Runtime class dictionary)
- gui.platform.base.requester.SequenceIDGenerator — DECLARES_PROPERTY → gui.platform.base.requester.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.platform.base.requester.SequenceIDGenerator — DECLARES_PROPERTY → gui.platform.base.requester.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.platform.base.requester.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.requester.Waiting — DECLARES_METHOD → gui.platform.base.requester.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.platform.base.requester.Waiting — DECLARES_METHOD → gui.platform.base.requester.Waiting.cancelCallback (Runtime class dictionary)
- gui.platform.base.requester.Waiting — DECLARES_METHOD → gui.platform.base.requester.Waiting.close (Runtime class dictionary)
- gui.platform.base.requester.Waiting — DECLARES_METHOD → gui.platform.base.requester.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.platform.base.requester.Waiting — DECLARES_METHOD → gui.platform.base.requester.Waiting.getWaiting (Runtime class dictionary)
- gui.platform.base.requester.Waiting — DECLARES_METHOD → gui.platform.base.requester.Waiting.getWaitingView (Runtime class dictionary)
- gui.platform.base.requester.Waiting — DECLARES_METHOD → gui.platform.base.requester.Waiting.hide (Runtime class dictionary)
- gui.platform.base.requester.Waiting — DECLARES_METHOD → gui.platform.base.requester.Waiting.isOpened (Runtime class dictionary)
- gui.platform.base.requester.Waiting — DECLARES_METHOD → gui.platform.base.requester.Waiting.isResumeLocked (Runtime class dictionary)
- gui.platform.base.requester.Waiting — DECLARES_METHOD → gui.platform.base.requester.Waiting.isSuspended (Runtime class dictionary)
- gui.platform.base.requester.Waiting — DECLARES_METHOD → gui.platform.base.requester.Waiting.isVisible (Runtime class dictionary)
- gui.platform.base.requester.Waiting — DECLARES_METHOD → gui.platform.base.requester.Waiting.resume (Runtime class dictionary)
- gui.platform.base.requester.Waiting — DECLARES_METHOD → gui.platform.base.requester.Waiting.rollback (Runtime class dictionary)
- gui.platform.base.requester.Waiting — DECLARES_METHOD → gui.platform.base.requester.Waiting.show (Runtime class dictionary)
- gui.platform.base.requester.Waiting — DECLARES_METHOD → gui.platform.base.requester.Waiting.snapshort (Runtime class dictionary)
- gui.platform.base.requester.Waiting — DECLARES_METHOD → gui.platform.base.requester.Waiting.suspend (Runtime class dictionary)
- gui.platform.base.requester.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.requester — IMPORTS → gui.platform.base.logger (Runtime module namespace reference)
- gui.platform.base.requester — IMPORTS → sys (Runtime module namespace reference)
- gui.platform.base.requester — IMPORTS → typing (Runtime module namespace reference)
- gui.platform.base.requester — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:36Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 43 relationships.
