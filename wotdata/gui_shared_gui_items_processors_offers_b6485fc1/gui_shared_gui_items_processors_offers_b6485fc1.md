# gui.shared.gui_items.processors.offers runtime API

- Module: gui.shared.gui_items.processors.offers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:43Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.processors.offers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BattleMattersOfferProcessor", 
    "BigWorld", 
    "ISystemMessages", 
    "MessageConfirmator", 
    "Processor", 
    "QuestAchievesFormatter", 
    "RES_FAILURE", 
    "RES_SUCCESS", 
    "ReceiveGiftConfirmator", 
    "ReceiveMultipleOfferGiftsProcessor", 
    "ReceiveOfferGiftProcessor", 
    "SCH_CLIENT_MSG_TYPE", 
    "SystemMessages", 
    "Waiting", 
    "WinbackMultipleOfferProcessor", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "json", 
    "logging", 
    "makeI18nError", 
    "makeSuccess", 
    "partial"
  ]
}

### gui.shared.gui_items.processors.offers.BattleMattersOfferProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BattleMattersOfferProcessor__systemMessages", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor"
  ]
}

### gui.shared.gui_items.processors.offers.BattleMattersOfferProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.BattleMattersOfferProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.ISystemMessages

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

### gui.shared.gui_items.processors.offers.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.ISystemMessages", 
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

### gui.shared.gui_items.processors.offers.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.ISystemMessages", 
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

### gui.shared.gui_items.processors.offers.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.offers.ISystemMessages"
}

### gui.shared.gui_items.processors.offers.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.ISystemMessages", 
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

### gui.shared.gui_items.processors.offers.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.ISystemMessages", 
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

### gui.shared.gui_items.processors.offers.MessageConfirmator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_makeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator"
  ]
}

### gui.shared.gui_items.processors.offers.MessageConfirmator._makeMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.MessageConfirmator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/plugins.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.Processor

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

### gui.shared.gui_items.processors.offers.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor", 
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

### gui.shared.gui_items.processors.offers.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor", 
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

### gui.shared.gui_items.processors.offers.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor", 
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

### gui.shared.gui_items.processors.offers.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor", 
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

### gui.shared.gui_items.processors.offers.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor", 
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

### gui.shared.gui_items.processors.offers.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor", 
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

### gui.shared.gui_items.processors.offers.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor", 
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

### gui.shared.gui_items.processors.offers.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor", 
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

### gui.shared.gui_items.processors.offers.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor", 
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

### gui.shared.gui_items.processors.offers.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor", 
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

### gui.shared.gui_items.processors.offers.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor", 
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

### gui.shared.gui_items.processors.offers.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Processor", 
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

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_QuestAchievesFormatter__extractBadges", 
    "_QuestAchievesFormatter__extractPets", 
    "_QuestAchievesFormatter__goodiesCache", 
    "_QuestAchievesFormatter__lobbyContext", 
    "_QuestAchievesFormatter__lootboxSystem", 
    "_QuestAchievesFormatter__makeQuestsAchieve", 
    "_SEPARATOR", 
    "_c11nService", 
    "_extractAchievements", 
    "_itemsCache", 
    "_processDogTags", 
    "_processLootBoxToken", 
    "_processTokens", 
    "formatQuestAchieves", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 147531, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter._processDogTags

- Kind: method
- Signature: (cls, dogTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dogTags"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter._processLootBoxToken

- Kind: method
- Signature: (cls, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "count"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.QuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.RES_FAILURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.processors.offers.RES_SUCCESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.processors.offers.ReceiveGiftConfirmator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_gfMakeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.MessageConfirmator"
  ]
}

### gui.shared.gui_items.processors.offers.ReceiveGiftConfirmator._gfMakeMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.ReceiveGiftConfirmator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ERROR_CODE_MULTI_ERROR", 
    "ERROR_DEFAULT_KEY", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.offers.Waiting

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

### gui.shared.gui_items.processors.offers.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting", 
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

### gui.shared.gui_items.processors.offers.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting", 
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

### gui.shared.gui_items.processors.offers.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting", 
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

### gui.shared.gui_items.processors.offers.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting", 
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

### gui.shared.gui_items.processors.offers.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting", 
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

### gui.shared.gui_items.processors.offers.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting", 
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

### gui.shared.gui_items.processors.offers.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting", 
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

### gui.shared.gui_items.processors.offers.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting", 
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

### gui.shared.gui_items.processors.offers.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting", 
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

### gui.shared.gui_items.processors.offers.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting", 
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

### gui.shared.gui_items.processors.offers.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting", 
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

### gui.shared.gui_items.processors.offers.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting", 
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

### gui.shared.gui_items.processors.offers.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting", 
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

### gui.shared.gui_items.processors.offers.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting", 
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

### gui.shared.gui_items.processors.offers.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting", 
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

### gui.shared.gui_items.processors.offers.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.Waiting", 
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

### gui.shared.gui_items.processors.offers.WinbackMultipleOfferProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_WinbackMultipleOfferProcessor__systemMessages", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor"
  ]
}

### gui.shared.gui_items.processors.offers.WinbackMultipleOfferProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.offers.WinbackMultipleOfferProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers._logger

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

### gui.shared.gui_items.processors.offers.makeI18nError

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "sysMsgKey", 
      "defaultSysMsgKey", 
      "auxData"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.processors.offers.makeSuccess

- Kind: function
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "userMsg", 
      "msgType", 
      "auxData", 
      "msgData", 
      "msgPriority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:enumerations.EnumItem>", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.offers.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.processors.offers.BattleMattersOfferProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.BattleMattersOfferProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.BattleMattersOfferProcessor — INHERITS → gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.ISystemMessages — DECLARES_METHOD → gui.shared.gui_items.processors.offers.ISystemMessages.destroy (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ISystemMessages — DECLARES_METHOD → gui.shared.gui_items.processors.offers.ISystemMessages.init (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ISystemMessages — DECLARES_METHOD → gui.shared.gui_items.processors.offers.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ISystemMessages — DECLARES_METHOD → gui.shared.gui_items.processors.offers.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ISystemMessages — DECLARES_PROPERTY → gui.shared.gui_items.processors.offers.ISystemMessages.proto (Runtime property descriptor)
- gui.shared.gui_items.processors.offers.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.MessageConfirmator — DECLARES_METHOD → gui.shared.gui_items.processors.offers.MessageConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.MessageConfirmator — INHERITS → gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.offers.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.offers.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.offers.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.offers.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.offers.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.offers.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.offers.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.offers.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.offers.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.QuestAchievesFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.ReceiveGiftConfirmator — DECLARES_METHOD → gui.shared.gui_items.processors.offers.ReceiveGiftConfirmator._gfMakeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ReceiveGiftConfirmator — INHERITS → gui.shared.gui_items.processors.plugins.MessageConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.SCH_CLIENT_MSG_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Waiting.cancelCallback (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Waiting.close (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Waiting.getWaiting (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Waiting.getWaitingView (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Waiting.hide (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Waiting.isOpened (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Waiting.isResumeLocked (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Waiting.isSuspended (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Waiting.isVisible (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Waiting.resume (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Waiting.rollback (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Waiting.show (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Waiting.snapshort (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.offers.Waiting.suspend (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.WinbackMultipleOfferProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.offers.WinbackMultipleOfferProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.offers.WinbackMultipleOfferProcessor — INHERITS → gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.offers.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.offers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.offers — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.offers — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.shared.gui_items.processors.offers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors.offers — IMPORTS → json (Runtime module namespace reference)
- gui.shared.gui_items.processors.offers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:43Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 70 relationships.
