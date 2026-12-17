# one_time_gift.gui.shared.processors runtime API

- Module: one_time_gift.gui.shared.processors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:19Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### one_time_gift.gui.shared.processors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AsyncDialogConfirmator", 
    "BaseOneTimeGiftRewardProcessor", 
    "BigWorld", 
    "ISystemMessages", 
    "OneTimeGiftAdditionalRewardProcessor", 
    "OneTimeGiftBranchRewardProcessor", 
    "OneTimeGiftCollectorsCompensationProcessor", 
    "OneTimeGiftWDRBranchRewardProcessor", 
    "OneTimeGiftWDRCompensationProcessor", 
    "Processor", 
    "SCH_CLIENT_MSG_TYPE", 
    "Waiting", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "showConfirmSelectionDialog", 
    "typing"
  ]
}

### one_time_gift.gui.shared.processors.AsyncDialogConfirmator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_confirm", 
    "_makeConfirm", 
    "getResult"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.AsyncConfirmator"
  ]
}

### one_time_gift.gui.shared.processors.AsyncDialogConfirmator._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.AsyncDialogConfirmator", 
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

### one_time_gift.gui.shared.processors.AsyncDialogConfirmator._makeConfirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.AsyncDialogConfirmator", 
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

### one_time_gift.gui.shared.processors.AsyncDialogConfirmator.getResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.AsyncDialogConfirmator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/plugins.py", 
    "first_line": 1637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_response", 
    "_systemMessages"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "callback", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/processors.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.shared.processors.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.processors.ISystemMessages"
}

### one_time_gift.gui.shared.processors.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.ISystemMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.shared.processors.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.ISystemMessages", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor"
  ]
}

### one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/processors.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/processors.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getConfirmDialogFunc", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor"
  ]
}

### one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor._getConfirmDialogFunc

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/processors.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/processors.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/processors.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor"
  ]
}

### one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/processors.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/processors.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.OneTimeGiftWDRBranchRewardProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor"
  ]
}

### one_time_gift.gui.shared.processors.OneTimeGiftWDRBranchRewardProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftWDRBranchRewardProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/processors.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor"
  ]
}

### one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/processors.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/processors.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.shared.processors.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Processor", 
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

### one_time_gift.gui.shared.processors.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Processor", 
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

### one_time_gift.gui.shared.processors.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Processor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Processor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "baseHandler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Processor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Processor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "callback", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Processor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugins"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pluginType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Processor", 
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

### one_time_gift.gui.shared.processors.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "OTG_ADDITIONAL_REWARDS_RECEIVED", 
    "OTG_COLLECTOR_REWARDS_RECEIVED", 
    "OTG_VEHICLES_RECEIVED", 
    "OTG_WDR_COMPENSATION_RECEIVED", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### one_time_gift.gui.shared.processors.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### one_time_gift.gui.shared.processors.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.processors._logger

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

### one_time_gift.gui.shared.processors.showConfirmSelectionDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- one_time_gift.gui.shared.processors.AsyncDialogConfirmator — DECLARES_METHOD → one_time_gift.gui.shared.processors.AsyncDialogConfirmator._confirm (Runtime class dictionary)
- one_time_gift.gui.shared.processors.AsyncDialogConfirmator — DECLARES_METHOD → one_time_gift.gui.shared.processors.AsyncDialogConfirmator._makeConfirm (Runtime class dictionary)
- one_time_gift.gui.shared.processors.AsyncDialogConfirmator — DECLARES_METHOD → one_time_gift.gui.shared.processors.AsyncDialogConfirmator.getResult (Runtime class dictionary)
- one_time_gift.gui.shared.processors.AsyncDialogConfirmator — INHERITS → gui.shared.gui_items.processors.plugins.AsyncConfirmator (Runtime class __bases__)
- one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor — DECLARES_METHOD → one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor._response (Runtime class dictionary)
- one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- one_time_gift.gui.shared.processors.ISystemMessages — DECLARES_METHOD → one_time_gift.gui.shared.processors.ISystemMessages.destroy (Runtime class dictionary)
- one_time_gift.gui.shared.processors.ISystemMessages — DECLARES_METHOD → one_time_gift.gui.shared.processors.ISystemMessages.init (Runtime class dictionary)
- one_time_gift.gui.shared.processors.ISystemMessages — DECLARES_METHOD → one_time_gift.gui.shared.processors.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- one_time_gift.gui.shared.processors.ISystemMessages — DECLARES_METHOD → one_time_gift.gui.shared.processors.ISystemMessages.pushMessage (Runtime class dictionary)
- one_time_gift.gui.shared.processors.ISystemMessages — DECLARES_PROPERTY → one_time_gift.gui.shared.processors.ISystemMessages.proto (Runtime property descriptor)
- one_time_gift.gui.shared.processors.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor — DECLARES_METHOD → one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor._request (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor — DECLARES_METHOD → one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor._successHandler (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor — INHERITS → one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor (Runtime class __bases__)
- one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor — DECLARES_METHOD → one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor._getConfirmDialogFunc (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor — DECLARES_METHOD → one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor._request (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor — DECLARES_METHOD → one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor._successHandler (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor — INHERITS → one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor (Runtime class __bases__)
- one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor — DECLARES_METHOD → one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor._request (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor — DECLARES_METHOD → one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor._successHandler (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor — INHERITS → one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor (Runtime class __bases__)
- one_time_gift.gui.shared.processors.OneTimeGiftWDRBranchRewardProcessor — DECLARES_METHOD → one_time_gift.gui.shared.processors.OneTimeGiftWDRBranchRewardProcessor._request (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftWDRBranchRewardProcessor — INHERITS → one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor (Runtime class __bases__)
- one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor — DECLARES_METHOD → one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor._request (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor — DECLARES_METHOD → one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor._successHandler (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor — INHERITS → one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor (Runtime class __bases__)
- one_time_gift.gui.shared.processors.Processor — DECLARES_METHOD → one_time_gift.gui.shared.processors.Processor._Processor__confirm (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor — DECLARES_METHOD → one_time_gift.gui.shared.processors.Processor._Processor__validate (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor — DECLARES_METHOD → one_time_gift.gui.shared.processors.Processor._errorHandler (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor — DECLARES_METHOD → one_time_gift.gui.shared.processors.Processor._getResCodeHandler (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor — DECLARES_METHOD → one_time_gift.gui.shared.processors.Processor._lockedVehicleHandler (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor — DECLARES_METHOD → one_time_gift.gui.shared.processors.Processor._request (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor — DECLARES_METHOD → one_time_gift.gui.shared.processors.Processor._response (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor — DECLARES_METHOD → one_time_gift.gui.shared.processors.Processor._successHandler (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor — DECLARES_METHOD → one_time_gift.gui.shared.processors.Processor.addPlugin (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor — DECLARES_METHOD → one_time_gift.gui.shared.processors.Processor.addPlugins (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor — DECLARES_METHOD → one_time_gift.gui.shared.processors.Processor.getPluginsByType (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor — DECLARES_METHOD → one_time_gift.gui.shared.processors.Processor.request (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.shared.processors.SCH_CLIENT_MSG_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- one_time_gift.gui.shared.processors.SCH_CLIENT_MSG_TYPE — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- one_time_gift.gui.shared.processors.Waiting — DECLARES_METHOD → one_time_gift.gui.shared.processors.Waiting._Waiting__getWaiting (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting — DECLARES_METHOD → one_time_gift.gui.shared.processors.Waiting.cancelCallback (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting — DECLARES_METHOD → one_time_gift.gui.shared.processors.Waiting.close (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting — DECLARES_METHOD → one_time_gift.gui.shared.processors.Waiting.getSuspendedWaiting (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting — DECLARES_METHOD → one_time_gift.gui.shared.processors.Waiting.getWaiting (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting — DECLARES_METHOD → one_time_gift.gui.shared.processors.Waiting.getWaitingView (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting — DECLARES_METHOD → one_time_gift.gui.shared.processors.Waiting.hide (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting — DECLARES_METHOD → one_time_gift.gui.shared.processors.Waiting.isOpened (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting — DECLARES_METHOD → one_time_gift.gui.shared.processors.Waiting.isResumeLocked (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting — DECLARES_METHOD → one_time_gift.gui.shared.processors.Waiting.isSuspended (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting — DECLARES_METHOD → one_time_gift.gui.shared.processors.Waiting.isVisible (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting — DECLARES_METHOD → one_time_gift.gui.shared.processors.Waiting.resume (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting — DECLARES_METHOD → one_time_gift.gui.shared.processors.Waiting.rollback (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting — DECLARES_METHOD → one_time_gift.gui.shared.processors.Waiting.show (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting — DECLARES_METHOD → one_time_gift.gui.shared.processors.Waiting.snapshort (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting — DECLARES_METHOD → one_time_gift.gui.shared.processors.Waiting.suspend (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.shared.processors — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- one_time_gift.gui.shared.processors — IMPORTS → BigWorld (Runtime module namespace reference)
- one_time_gift.gui.shared.processors — IMPORTS → helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.shared.processors — IMPORTS → logging (Runtime module namespace reference)
- one_time_gift.gui.shared.processors — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:19Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 64 relationships.
