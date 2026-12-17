# resource_well.gui.feature.number_requester runtime API

- Module: resource_well.gui.feature.number_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:47Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### resource_well.gui.feature.number_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AsyncSemaphore", 
    "BrokenPromiseError", 
    "Event", 
    "IReactiveCommunicationService", 
    "ResourceWellNumberRequester", 
    "Subscription", 
    "_NO_VEHICLES_VALUE", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getNumberChannelName", 
    "json", 
    "logging", 
    "str", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### resource_well.gui.feature.number_requester.AsyncSemaphore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_cancel", 
    "acquire", 
    "destroy", 
    "release"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

### resource_well.gui.feature.number_requester.AsyncSemaphore._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.AsyncSemaphore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "promise"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.AsyncSemaphore.acquire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.AsyncSemaphore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.AsyncSemaphore.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.AsyncSemaphore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.AsyncSemaphore.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.AsyncSemaphore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.BrokenPromiseError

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

### resource_well.gui.feature.number_requester.Event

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

### resource_well.gui.feature.number_requester.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.Event", 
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

### resource_well.gui.feature.number_requester.IReactiveCommunicationService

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

### resource_well.gui.feature.number_requester.IReactiveCommunicationService.getChannelHistory

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.IReactiveCommunicationService", 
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

### resource_well.gui.feature.number_requester.IReactiveCommunicationService.getChannelStatus

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.IReactiveCommunicationService", 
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

### resource_well.gui.feature.number_requester.IReactiveCommunicationService.getLastMessageFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.IReactiveCommunicationService", 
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

### resource_well.gui.feature.number_requester.IReactiveCommunicationService.isChannelSubscriptionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.number_requester.IReactiveCommunicationService"
}

### resource_well.gui.feature.number_requester.IReactiveCommunicationService.subscribeToChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.IReactiveCommunicationService", 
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

### resource_well.gui.feature.number_requester.IReactiveCommunicationService.unsubscribeFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.IReactiveCommunicationService", 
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

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ResourceWellNumberRequester__getChannelName", 
    "_ResourceWellNumberRequester__onClosed", 
    "_ResourceWellNumberRequester__onMessage", 
    "_ResourceWellNumberRequester__reactiveCommunication", 
    "_ResourceWellNumberRequester__subscribe", 
    "_ResourceWellNumberRequester__unsubscribe", 
    "clear", 
    "getGivenValues", 
    "getRemainingValues", 
    "getValuesLeft", 
    "isActive", 
    "isDataAvailable", 
    "setInitialValues", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__getChannelName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__onClosed

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__onMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__subscribe

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.getGivenValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.getRemainingValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.getValuesLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester"
}

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.isDataAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.setInitialValues

- Kind: method
- Signature: (self, initialValues)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initialValues"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.ResourceWellNumberRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.Subscription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Subscription__channel", 
    "_Subscription__em", 
    "channel", 
    "clear", 
    "onClosed", 
    "onMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.feature.number_requester.Subscription.channel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.number_requester.Subscription"
}

### resource_well.gui.feature.number_requester.Subscription.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.Subscription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/channel.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester._NO_VEHICLES_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### resource_well.gui.feature.number_requester._logger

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

### resource_well.gui.feature.number_requester.getNumberChannelName

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.feature.number_requester.str

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "format_map", 
    "index", 
    "isidentifier", 
    "isprintable", 
    "join", 
    "maketrans", 
    "no_convert_msg", 
    "partition", 
    "replace", 
    "rfind", 
    "rpartition", 
    "rsplit", 
    "split", 
    "splitlines", 
    "startswith", 
    "translate", 
    "unorderable_err"
  ], 
  "bases": [
    "__builtin__.unicode"
  ]
}

### resource_well.gui.feature.number_requester.str.decode

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.str.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "encoding", 
      "errors"
    ], 
    "code_flags": 67, 
    "defaults": [
      "utf-8", 
      "strict"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.str.endswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.feature.number_requester.str.find

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.feature.number_requester.str.format_map

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.str.index

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.feature.number_requester.str.isidentifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.str.isprintable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.str.join

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.str.maketrans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "y", 
      "z"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.str.partition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.feature.number_requester.str.replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.feature.number_requester.str.rfind

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.feature.number_requester.str.rpartition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.feature.number_requester.str.rsplit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.feature.number_requester.str.split

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.feature.number_requester.str.splitlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keepends"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.str.startswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.feature.number_requester.str.translate

- Kind: method
- Signature: (self, table)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.number_requester.str", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "table"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.wg_async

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.feature.number_requester.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- resource_well.gui.feature.number_requester.AsyncSemaphore — DECLARES_METHOD → resource_well.gui.feature.number_requester.AsyncSemaphore._cancel (Runtime class dictionary)
- resource_well.gui.feature.number_requester.AsyncSemaphore — DECLARES_METHOD → resource_well.gui.feature.number_requester.AsyncSemaphore.acquire (Runtime class dictionary)
- resource_well.gui.feature.number_requester.AsyncSemaphore — DECLARES_METHOD → resource_well.gui.feature.number_requester.AsyncSemaphore.destroy (Runtime class dictionary)
- resource_well.gui.feature.number_requester.AsyncSemaphore — DECLARES_METHOD → resource_well.gui.feature.number_requester.AsyncSemaphore.release (Runtime class dictionary)
- resource_well.gui.feature.number_requester.AsyncSemaphore — INHERITS → wg_async.AsyncObject (Runtime class __bases__)
- resource_well.gui.feature.number_requester.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- resource_well.gui.feature.number_requester.Event — DECLARES_METHOD → resource_well.gui.feature.number_requester.Event.clear (Runtime class dictionary)
- resource_well.gui.feature.number_requester.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- resource_well.gui.feature.number_requester.IReactiveCommunicationService — DECLARES_METHOD → resource_well.gui.feature.number_requester.IReactiveCommunicationService.getChannelHistory (Runtime class dictionary)
- resource_well.gui.feature.number_requester.IReactiveCommunicationService — DECLARES_METHOD → resource_well.gui.feature.number_requester.IReactiveCommunicationService.getChannelStatus (Runtime class dictionary)
- resource_well.gui.feature.number_requester.IReactiveCommunicationService — DECLARES_METHOD → resource_well.gui.feature.number_requester.IReactiveCommunicationService.getLastMessageFromChannel (Runtime class dictionary)
- resource_well.gui.feature.number_requester.IReactiveCommunicationService — DECLARES_METHOD → resource_well.gui.feature.number_requester.IReactiveCommunicationService.subscribeToChannel (Runtime class dictionary)
- resource_well.gui.feature.number_requester.IReactiveCommunicationService — DECLARES_METHOD → resource_well.gui.feature.number_requester.IReactiveCommunicationService.unsubscribeFromChannel (Runtime class dictionary)
- resource_well.gui.feature.number_requester.IReactiveCommunicationService — DECLARES_PROPERTY → resource_well.gui.feature.number_requester.IReactiveCommunicationService.isChannelSubscriptionAvailable (Runtime property descriptor)
- resource_well.gui.feature.number_requester.IReactiveCommunicationService — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__getChannelName (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__onClosed (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__onMessage (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__subscribe (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.feature.number_requester.ResourceWellNumberRequester._ResourceWellNumberRequester__unsubscribe (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.feature.number_requester.ResourceWellNumberRequester.clear (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.feature.number_requester.ResourceWellNumberRequester.getGivenValues (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.feature.number_requester.ResourceWellNumberRequester.getRemainingValues (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.feature.number_requester.ResourceWellNumberRequester.getValuesLeft (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.feature.number_requester.ResourceWellNumberRequester.isDataAvailable (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.feature.number_requester.ResourceWellNumberRequester.setInitialValues (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.feature.number_requester.ResourceWellNumberRequester.start (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.feature.number_requester.ResourceWellNumberRequester.stop (Runtime class dictionary)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester — DECLARES_PROPERTY → resource_well.gui.feature.number_requester.ResourceWellNumberRequester.isActive (Runtime property descriptor)
- resource_well.gui.feature.number_requester.ResourceWellNumberRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.number_requester.Subscription — DECLARES_METHOD → resource_well.gui.feature.number_requester.Subscription.clear (Runtime class dictionary)
- resource_well.gui.feature.number_requester.Subscription — DECLARES_PROPERTY → resource_well.gui.feature.number_requester.Subscription.channel (Runtime property descriptor)
- resource_well.gui.feature.number_requester.Subscription — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.decode (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.encode (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.endswith (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.find (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.format_map (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.index (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.isidentifier (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.isprintable (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.join (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.maketrans (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.partition (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.replace (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.rfind (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.rpartition (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.rsplit (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.split (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.splitlines (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.startswith (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — DECLARES_METHOD → resource_well.gui.feature.number_requester.str.translate (Runtime class dictionary)
- resource_well.gui.feature.number_requester.str — INHERITS → __builtin__.unicode (Runtime class __bases__)
- resource_well.gui.feature.number_requester — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- resource_well.gui.feature.number_requester — IMPORTS → helpers.dependency (Runtime module namespace reference)
- resource_well.gui.feature.number_requester — IMPORTS → json (Runtime module namespace reference)
- resource_well.gui.feature.number_requester — IMPORTS → logging (Runtime module namespace reference)
- resource_well.gui.feature.number_requester — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:47Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 58 relationships.
