# web.client_web_api.reactive_comm runtime API

- Module: web.client_web_api.reactive_comm
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:24Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### web.client_web_api.reactive_comm

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "C2WHandler", 
    "IReactiveCommunicationService", 
    "ReactiveCommunicationEventHandler", 
    "absolute_import", 
    "c2w", 
    "dependency"
  ]
}

### web.client_web_api.reactive_comm.C2WHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.client_web_api.reactive_comm.C2WHandler._C2WHandler__cachePrevious

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.reactive_comm.C2WHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eTime", 
      "eType", 
      "eData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.reactive_comm.C2WHandler._C2WHandler__hashedEvent

- Kind: method
- Signature: (webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.reactive_comm.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "webEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.reactive_comm.C2WHandler._C2WHandler__isDuplicate

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.reactive_comm.C2WHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eTime", 
      "eType", 
      "eData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.reactive_comm.C2WHandler._sendWebEvent

- Kind: method
- Signature: (self, webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.reactive_comm.C2WHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "webEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.reactive_comm.C2WHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.reactive_comm.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.reactive_comm.C2WHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.reactive_comm.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.reactive_comm.C2WHandler.preventIdentical

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.reactive_comm.C2WHandler"
}

### web.client_web_api.reactive_comm.IReactiveCommunicationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getChannelHistory", 
    "getChannelStatus", 
    "getLastMessageFromChannel", 
    "isChannelSubscriptionAvailable", 
    "onChannelClosed", 
    "onChannelMessage", 
    "onSubscriptionClosed", 
    "subscribeToChannel", 
    "unsubscribeFromChannel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### web.client_web_api.reactive_comm.IReactiveCommunicationService.getChannelHistory

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.reactive_comm.IReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.reactive_comm.IReactiveCommunicationService.getChannelStatus

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.reactive_comm.IReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2835, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.reactive_comm.IReactiveCommunicationService.getLastMessageFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.reactive_comm.IReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.reactive_comm.IReactiveCommunicationService.isChannelSubscriptionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.reactive_comm.IReactiveCommunicationService"
}

### web.client_web_api.reactive_comm.IReactiveCommunicationService.subscribeToChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.reactive_comm.IReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.reactive_comm.IReactiveCommunicationService.unsubscribeFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.reactive_comm.IReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ReactiveCommunicationEventHandler__onChannelMessage", 
    "_ReactiveCommunicationEventHandler__onSubscriptionClosed", 
    "_ReactiveCommunicationEventHandler__service", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler._ReactiveCommunicationEventHandler__onChannelMessage

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler._ReactiveCommunicationEventHandler__onSubscriptionClosed

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/reactive_comm/__init__.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/reactive_comm/__init__.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler.preventIdentical

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler"
}

### web.client_web_api.reactive_comm.c2w

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "preventIdentical"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 77, 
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

- web.client_web_api.reactive_comm.C2WHandler — DECLARES_METHOD → web.client_web_api.reactive_comm.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.reactive_comm.C2WHandler — DECLARES_METHOD → web.client_web_api.reactive_comm.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.reactive_comm.C2WHandler — DECLARES_METHOD → web.client_web_api.reactive_comm.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.reactive_comm.C2WHandler — DECLARES_METHOD → web.client_web_api.reactive_comm.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.reactive_comm.C2WHandler — DECLARES_METHOD → web.client_web_api.reactive_comm.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.reactive_comm.C2WHandler — DECLARES_METHOD → web.client_web_api.reactive_comm.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.reactive_comm.C2WHandler — DECLARES_PROPERTY → web.client_web_api.reactive_comm.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.reactive_comm.C2WHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.reactive_comm.IReactiveCommunicationService — DECLARES_METHOD → web.client_web_api.reactive_comm.IReactiveCommunicationService.getChannelHistory (Runtime class dictionary)
- web.client_web_api.reactive_comm.IReactiveCommunicationService — DECLARES_METHOD → web.client_web_api.reactive_comm.IReactiveCommunicationService.getChannelStatus (Runtime class dictionary)
- web.client_web_api.reactive_comm.IReactiveCommunicationService — DECLARES_METHOD → web.client_web_api.reactive_comm.IReactiveCommunicationService.getLastMessageFromChannel (Runtime class dictionary)
- web.client_web_api.reactive_comm.IReactiveCommunicationService — DECLARES_METHOD → web.client_web_api.reactive_comm.IReactiveCommunicationService.subscribeToChannel (Runtime class dictionary)
- web.client_web_api.reactive_comm.IReactiveCommunicationService — DECLARES_METHOD → web.client_web_api.reactive_comm.IReactiveCommunicationService.unsubscribeFromChannel (Runtime class dictionary)
- web.client_web_api.reactive_comm.IReactiveCommunicationService — DECLARES_PROPERTY → web.client_web_api.reactive_comm.IReactiveCommunicationService.isChannelSubscriptionAvailable (Runtime property descriptor)
- web.client_web_api.reactive_comm.IReactiveCommunicationService — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler — DECLARES_METHOD → web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler._ReactiveCommunicationEventHandler__onChannelMessage (Runtime class dictionary)
- web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler — DECLARES_METHOD → web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler._ReactiveCommunicationEventHandler__onSubscriptionClosed (Runtime class dictionary)
- web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler — DECLARES_METHOD → web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler.fini (Runtime class dictionary)
- web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler — DECLARES_METHOD → web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler.init (Runtime class dictionary)
- web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler — DECLARES_PROPERTY → web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.reactive_comm.ReactiveCommunicationEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.reactive_comm — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:24Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 22 relationships.
