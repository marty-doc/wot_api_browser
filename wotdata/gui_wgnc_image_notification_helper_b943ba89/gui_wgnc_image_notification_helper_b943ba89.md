# gui.wgnc.image_notification_helper runtime API

- Module: gui.wgnc.image_notification_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:44Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.wgnc.image_notification_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CallbackDelayer", 
    "R", 
    "SystemMessages", 
    "WebImageHelper", 
    "_logger", 
    "_packImageBlock", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "getTextureLinkByID", 
    "getWebCache", 
    "logging", 
    "showPaymentMethodLinkNotification", 
    "showPaymentMethodUnlinkNotification"
  ]
}

### gui.wgnc.image_notification_helper.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.wgnc.image_notification_helper.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.image_notification_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgnc.image_notification_helper.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.image_notification_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.image_notification_helper.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.image_notification_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgnc.image_notification_helper.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.image_notification_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.image_notification_helper.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.image_notification_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.image_notification_helper.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.image_notification_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.image_notification_helper.WebImageHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_WebImageHelper__DEFAULT_TIMEOUT", 
    "_WebImageHelper__callMethod", 
    "_WebImageHelper__callbackDelayer", 
    "_WebImageHelper__callbackMethod", 
    "_WebImageHelper__defLocalDirPath", 
    "_WebImageHelper__imageUrl", 
    "_WebImageHelper__onTimer", 
    "_WebImageHelper__stop", 
    "_WebImageHelper__webCache", 
    "getLocalPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.image_notification_helper.WebImageHelper._WebImageHelper__callMethod

- Kind: method
- Signature: (self, localPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.image_notification_helper.WebImageHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "localPath"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/image_notification_helper.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.image_notification_helper.WebImageHelper._WebImageHelper__onTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.image_notification_helper.WebImageHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/image_notification_helper.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.image_notification_helper.WebImageHelper._WebImageHelper__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.image_notification_helper.WebImageHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/image_notification_helper.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.image_notification_helper.WebImageHelper.getLocalPath

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.image_notification_helper.WebImageHelper", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgnc.image_notification_helper._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.wgnc.image_notification_helper._packImageBlock

- Kind: function
- Signature: (imagePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "imagePath"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/image_notification_helper.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.image_notification_helper.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.image_notification_helper.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.image_notification_helper.getTextureLinkByID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "imageID", 
      "prefix"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "img://"
    ], 
    "filename": "scripts/client/gui/shared/image_helper.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.image_notification_helper.getWebCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.image_notification_helper.showPaymentMethodLinkNotification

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgnc.image_notification_helper.showPaymentMethodUnlinkNotification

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.wgnc.image_notification_helper.CallbackDelayer — DECLARES_METHOD → gui.wgnc.image_notification_helper.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.wgnc.image_notification_helper.CallbackDelayer — DECLARES_METHOD → gui.wgnc.image_notification_helper.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.wgnc.image_notification_helper.CallbackDelayer — DECLARES_METHOD → gui.wgnc.image_notification_helper.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.wgnc.image_notification_helper.CallbackDelayer — DECLARES_METHOD → gui.wgnc.image_notification_helper.CallbackDelayer.destroy (Runtime class dictionary)
- gui.wgnc.image_notification_helper.CallbackDelayer — DECLARES_METHOD → gui.wgnc.image_notification_helper.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.wgnc.image_notification_helper.CallbackDelayer — DECLARES_METHOD → gui.wgnc.image_notification_helper.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.wgnc.image_notification_helper.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.wgnc.image_notification_helper.WebImageHelper — DECLARES_METHOD → gui.wgnc.image_notification_helper.WebImageHelper._WebImageHelper__callMethod (Runtime class dictionary)
- gui.wgnc.image_notification_helper.WebImageHelper — DECLARES_METHOD → gui.wgnc.image_notification_helper.WebImageHelper._WebImageHelper__onTimer (Runtime class dictionary)
- gui.wgnc.image_notification_helper.WebImageHelper — DECLARES_METHOD → gui.wgnc.image_notification_helper.WebImageHelper._WebImageHelper__stop (Runtime class dictionary)
- gui.wgnc.image_notification_helper.WebImageHelper — DECLARES_METHOD → gui.wgnc.image_notification_helper.WebImageHelper.getLocalPath (Runtime class dictionary)
- gui.wgnc.image_notification_helper.WebImageHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.image_notification_helper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.wgnc.image_notification_helper — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.wgnc.image_notification_helper — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.wgnc.image_notification_helper — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:44Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 16 relationships.
