# messenger.formatters.auto_boxes_subformatters runtime API

- Module: messenger.formatters.auto_boxes_subformatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:02Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### messenger.formatters.auto_boxes_subformatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL_LUNAR_NY_LOOT_BOX_TYPES", 
    "AsyncAutoLootBoxSubFormatter", 
    "AutoLootBoxSubFormatter", 
    "BADGES_BLOCK", 
    "BigWorld", 
    "DEFAULT_EVENT_NAME", 
    "EventBoxesFormatter", 
    "IAutoLootBoxSubFormatter", 
    "IItemsCache", 
    "LootBoxAchievesFormatter", 
    "LootBoxSystemAutoOpenFormatter", 
    "LunarNYEnvelopeAutoOpenFormatter", 
    "MessageData", 
    "NotificationPathPart", 
    "NotificationPriorityLevel", 
    "QuestAchievesFormatter", 
    "R", 
    "ServiceChannelFormatter", 
    "SyncAutoLootBoxSubFormatter", 
    "TEXT_RESOURCE_PREFIX", 
    "WTLootBoxes", 
    "WaitItemsSyncFormatter", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_settings", 
    "getAchievementFactory", 
    "getCustomizationItemData", 
    "getMergedBonusesFromDicts", 
    "getRewardsForBoxes", 
    "getTextResource", 
    "preformatRewardsInfo", 
    "typing", 
    "viewitems"
  ]
}

### messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter", 
    "messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter"
  ]
}

### messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_AutoLootBoxSubFormatter__itemsCache", 
    "_isBoxOfRequiredTypes", 
    "getBoxesOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter"
  ]
}

### messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter._isBoxOfRequiredTypes

- Kind: method
- Signature: (cls, boxID, boxTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "boxID", 
      "boxTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter.getBoxesOfThisGroup

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.BADGES_BLOCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.formatters.auto_boxes_subformatters.DEFAULT_EVENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EventBoxesFormatter__getFormattedBoxes", 
    "_EventBoxesFormatter__itemsCache", 
    "_getMessageTemplate", 
    "_getTextResPath", 
    "_isBoxOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter"
  ]
}

### messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter._EventBoxesFormatter__getFormattedBoxes

- Kind: method
- Signature: (self, message, openedBoxesIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "openedBoxesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter._getMessageTemplate

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter._getTextResPath

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter._isBoxOfThisGroup

- Kind: method
- Signature: (cls, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter", 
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

### messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isBoxOfRequiredTypes", 
    "_isBoxOfThisGroup", 
    "getBoxesOfThisGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter._isBoxOfRequiredTypes

- Kind: method
- Signature: (cls, boxID, boxTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "boxID", 
      "boxTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter._isBoxOfThisGroup

- Kind: method
- Signature: (cls, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter.getBoxesOfThisGroup

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### messenger.formatters.auto_boxes_subformatters.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IItemsCache"
}

### messenger.formatters.auto_boxes_subformatters.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IItemsCache"
}

### messenger.formatters.auto_boxes_subformatters.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IItemsCache"
}

### messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_extractAchievements", 
    "_processTokens"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LootBoxSystemAutoOpenFormatter__BREAK", 
    "_LootBoxSystemAutoOpenFormatter__MESSAGE_TEMPLATE", 
    "_LootBoxSystemAutoOpenFormatter__getEventNames", 
    "_LootBoxSystemAutoOpenFormatter__getMessage", 
    "format", 
    "getBoxesOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter"
  ]
}

### messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter._LootBoxSystemAutoOpenFormatter__getEventNames

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter._LootBoxSystemAutoOpenFormatter__getMessage

- Kind: method
- Signature: (self, message, openedBoxes, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "message", 
      "openedBoxes", 
      "eventName"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter", 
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

### messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter.getBoxesOfThisGroup

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DECAL_TYPE_NAME", 
    "_LunarNYEnvelopeAutoOpenFormatter__MESSAGE_TEMPLATE", 
    "_LunarNYEnvelopeAutoOpenFormatter__extractAchievements", 
    "_LunarNYEnvelopeAutoOpenFormatter__makeAchieve", 
    "_LunarNYEnvelopeAutoOpenFormatter__makeDecalsString", 
    "_isBoxOfThisGroup", 
    "format", 
    "formatAchieves"
  ], 
  "bases": [
    "messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter"
  ]
}

### messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter._LunarNYEnvelopeAutoOpenFormatter__extractAchievements

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter._LunarNYEnvelopeAutoOpenFormatter__makeAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter._LunarNYEnvelopeAutoOpenFormatter__makeDecalsString

- Kind: method
- Signature: (cls, customizations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "customizations"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter._isBoxOfThisGroup

- Kind: method
- Signature: (cls, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter", 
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

### messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter.formatAchieves

- Kind: method
- Signature: (cls, rewards, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "rewards", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/auto_boxes_subformatters.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.MessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MessageData(data, settings)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.formatters.auto_boxes_subformatters.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.MessageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.MessageData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.MessageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.formatters.auto_boxes_subformatters.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.auto_boxes_subformatters.MessageData"
}

### messenger.formatters.auto_boxes_subformatters.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.auto_boxes_subformatters.MessageData"
}

### messenger.formatters.auto_boxes_subformatters.NotificationPathPart

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AUTOOPEN", 
    "COUNT", 
    "HEADER", 
    "MAIN", 
    "TEXT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### messenger.formatters.auto_boxes_subformatters.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.auto_boxes_subformatters.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter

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

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter", 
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

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter", 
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

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter", 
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

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter", 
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

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._processDogTags

- Kind: method
- Signature: (cls, dogTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter", 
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

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._processLootBoxToken

- Kind: method
- Signature: (cls, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter", 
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

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter", 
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

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter", 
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

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter", 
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

### messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "data", 
      "key", 
      "priorityLevel", 
      "messageType", 
      "messageSubtype", 
      "decorator"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.SyncAutoLootBoxSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter"
  ]
}

### messenger.formatters.auto_boxes_subformatters.TEXT_RESOURCE_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.formatters.auto_boxes_subformatters.WTLootBoxes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "WT_BOSS", 
    "WT_HUNTER", 
    "WT_SPECIAL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_WaitItemsSyncFormatter__onSyncCompleted", 
    "_WaitItemsSyncFormatter__registerHandler", 
    "_WaitItemsSyncFormatter__unregisterHandler", 
    "_itemsCache", 
    "_waitForSyncItems", 
    "isAsync"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 646, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter._waitForSyncItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter", 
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

### messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.adisp_async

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

### messenger.formatters.auto_boxes_subformatters.adisp_process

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

### messenger.formatters.auto_boxes_subformatters.getAchievementFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "record", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.getCustomizationItemData

- Kind: function
- Signature: (itemId, customizationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemId", 
      "customizationName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.getMergedBonusesFromDicts

- Kind: function
- Signature: (bonusesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusesList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 4145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.getRewardsForBoxes

- Kind: function
- Signature: (message, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "message", 
      "boxIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.getTextResource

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

### messenger.formatters.auto_boxes_subformatters.preformatRewardsInfo

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/awards.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.auto_boxes_subformatters.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter — INHERITS → messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter._isBoxOfRequiredTypes (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter.getBoxesOfThisGroup (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter — INHERITS → messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter._EventBoxesFormatter__getFormattedBoxes (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter._getMessageTemplate (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter._getTextResPath (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter._isBoxOfThisGroup (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter.format (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter — INHERITS → messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter._isBoxOfRequiredTypes (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter._isBoxOfThisGroup (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter.getBoxesOfThisGroup (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.IItemsCache — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.IItemsCache.fini (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.IItemsCache — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.IItemsCache.init (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.IItemsCache — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.IItemsCache.onDisconnected (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.IItemsCache — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.IItemsCache.update (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.IItemsCache — DECLARES_PROPERTY → messenger.formatters.auto_boxes_subformatters.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- messenger.formatters.auto_boxes_subformatters.IItemsCache — DECLARES_PROPERTY → messenger.formatters.auto_boxes_subformatters.IItemsCache.items (Runtime property descriptor)
- messenger.formatters.auto_boxes_subformatters.IItemsCache — DECLARES_PROPERTY → messenger.formatters.auto_boxes_subformatters.IItemsCache.waitForSync (Runtime property descriptor)
- messenger.formatters.auto_boxes_subformatters.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter._extractAchievements (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter._LootBoxSystemAutoOpenFormatter__getEventNames (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter._LootBoxSystemAutoOpenFormatter__getMessage (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter.format (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter.getBoxesOfThisGroup (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter — INHERITS → messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter._LunarNYEnvelopeAutoOpenFormatter__extractAchievements (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter._LunarNYEnvelopeAutoOpenFormatter__makeAchieve (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter._LunarNYEnvelopeAutoOpenFormatter__makeDecalsString (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter._isBoxOfThisGroup (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter.format (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter.formatAchieves (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter — INHERITS → messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.MessageData — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.MessageData._asdict (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.MessageData — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.MessageData._make (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.MessageData — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.MessageData._replace (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.MessageData — DECLARES_PROPERTY → messenger.formatters.auto_boxes_subformatters.MessageData.data (Runtime property descriptor)
- messenger.formatters.auto_boxes_subformatters.MessageData — DECLARES_PROPERTY → messenger.formatters.auto_boxes_subformatters.MessageData.settings (Runtime property descriptor)
- messenger.formatters.auto_boxes_subformatters.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.NotificationPathPart — INHERITS → __builtin__.str (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.NotificationPathPart — INHERITS → enum.Enum (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.NotificationPriorityLevel — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter.format (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.SyncAutoLootBoxSubFormatter — INHERITS → messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.SyncAutoLootBoxSubFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.WTLootBoxes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter._waitForSyncItems (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter — DECLARES_METHOD → messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter.isAsync (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.formatters.auto_boxes_subformatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- messenger.formatters.auto_boxes_subformatters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.formatters.auto_boxes_subformatters — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:02Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 77 relationships.
